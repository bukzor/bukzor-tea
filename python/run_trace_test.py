"""A run's trace checks another run: replayed against a run with a fault, it
names the first record that run does not reproduce. Each run here is wrong in
one way a binding's could be.
"""

from collections.abc import Hashable, Mapping, Sequence
from dataclasses import dataclass
from typing import Literal, override

import pytest

import ask
import canvas
from tea import browser, hosting, tea, testing
from traces import SPEC, TRACES

type Fault = Literal["messages reversed", "machine not reset", "hold dropped"]


@dataclass(frozen=True)
class Misrun[S, M, V, C]:
    """A run, every machine it has stepped, and the subscriptions it held first."""

    run: testing.Run[S, M, V, C]
    kept: Mapping[Hashable, testing.Mealy[M]]
    first: Sequence[tea.Subscription[M]]


@dataclass(frozen=True)
class Misrunning[S, M, V, C](
    tea.Machine[Misrun[S, M, V, C], object, V, testing.Output[M, V, C]]
):
    """`Running(program)`, but for `fault`: it gives an event's messages in
    reverse; or it starts a subscription taken up again where its machine was
    dropped; or its outputs hold, always, the subscriptions held first, so
    `Changes` never asks for a second `Hold`.
    """

    program: tea.Machine[S, M, V, C]
    fault: Fault

    @override
    def init(self) -> Misrun[S, M, V, C]:
        run = hosting.Running(self.program).init()
        return Misrun(run, {}, tuple(s for s, _ in run.machines.values()))

    @override
    def update(
        self, mis: Misrun[S, M, V, C], event: object
    ) -> tea.Next[Misrun[S, M, V, C], testing.Output[M, V, C]]:
        stepped = {k: m.step(event) for k, (_, m) in mis.run.machines.items()}
        given_by: dict[Hashable, tuple[M, set[Hashable]]] = {}
        for held_key, (_, messages) in stepped.items():
            for message in messages:
                given_by.setdefault(testing.key(message), (message, set()))[1].add(
                    held_key
                )
        turns = list(given_by.values())
        if self.fault == "messages reversed":
            turns.reverse()
        state = mis.run.state
        held = {k: s for k, (s, _) in mis.run.machines.items()}
        held_throughout = set(held)
        outputs: list[testing.Output[M, V, C]] = []
        for message, givers in turns:
            if givers.isdisjoint(held):
                continue
            state, output = testing.step(self.program, state, message)
            outputs.append(output)
            held = {testing.key(s): s for s in output.subscriptions}
            held_throughout.intersection_update(held)
        stepped_machines = {k: m for k, (m, _) in stepped.items()}
        kept = {**mis.kept, **stepped_machines}
        resumed = (
            kept
            if self.fault == "machine not reset"
            else {k: m for k, m in stepped_machines.items() if k in held_throughout}
        )
        machines = {k: (s, resumed.get(k, s)) for k, s in held.items()}
        run = testing.Run(self.program, state, machines)
        if self.fault == "hold dropped":
            outputs = [testing.Output(o.caused, mis.first, o.view) for o in outputs]
        return Misrun(run, kept, mis.first), outputs

    @override
    def subscriptions(self, mis: Misrun[S, M, V, C]) -> Sequence[tea.Subscription[M]]:
        return self.program.subscriptions(mis.run.state)

    @override
    def view(self, mis: Misrun[S, M, V, C]) -> V:
        return self.program.view(mis.run.state)


def on_disk(path: str) -> list[testing.Record]:
    """The records of the spec's trace at `path`, read back."""
    (trace,) = (t for t in TRACES if t.path == SPEC / path)
    lines = trace.path.read_text(encoding="utf-8").splitlines()
    return [testing.from_json(line, trace.known) for line in lines]


def first_unreproduced[S, M, V, C](
    program: tea.Machine[S, M, V, C], fault: Fault, records: Sequence[testing.Record]
) -> object:
    """The event of the first record `program`'s run with `fault` does not
    reproduce.
    """
    divergence = next(testing.replay(Misrunning(program, fault), records))
    assert isinstance(divergence.record, testing.Updated), divergence
    return divergence.record.message


class DescribeReplayOfARun:
    def it_names_a_run_that_gives_an_events_messages_out_of_order(self):
        records = on_disk("ask/traces/two-side-by-side.jsonl")
        askers = tea.MachinePair(ask.Asker(), ask.Asker())

        assert first_unreproduced(askers, "messages reversed", records) == (
            tea.Started()
        )

    @pytest.mark.parametrize(
        ("program", "path"),
        [
            (testing.HeldAgain(), "held-again/traces/a-tick-then-held-again.jsonl"),
            (
                testing.HeldAgainWithinAnEvent(),
                "held-again/traces/held-again-within-an-event.jsonl",
            ),
        ],
        ids=["across two events", "within one"],
    )
    def it_names_a_run_that_starts_a_subscription_where_it_was_dropped(
        self, program: tea.Machine[object, object, object, object], path: str
    ):
        assert (
            first_unreproduced(program, "machine not reset", on_disk(path))
            == testing.Poke()
        )

    def it_names_a_run_whose_output_drops_a_hold(self):
        records = on_disk("canvas/traces/run-pause-step.jsonl")

        assert first_unreproduced(canvas.CANVAS, "hold dropped", records) == (
            browser.KeyDown(browser.Key("r"))
        )
