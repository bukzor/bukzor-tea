"""A run's trace checks another run: replayed against a run with a fault, it
names the first record that run does not reproduce. Each run here is wrong in
one way a binding's could be.
"""

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from typing import Literal, override

import pytest

import ask
import canvas
from tea import browser, tea
from tea.core.core import Machine, Mealy, Next, Output, Run, Running, Subscription, step
from tea.core.fixtures import HeldAgain, HeldAgainWithinAnEvent, Poke
from tea.record.record import Record, Updated, from_json, replay
from traces import SPEC, TRACES

type Fault = Literal["messages reversed", "machine not reset", "hold dropped"]


@dataclass(frozen=True)
class Misrun[S, M, V, C]:
    """A run, every machine it has stepped, and the subscriptions it held first."""

    run: Run[S, M, V, C]
    kept: Mapping[Subscription[M], Mealy[M]]
    first: Sequence[Subscription[M]]


@dataclass(frozen=True)
class Misrunning[S, M, V, C](Machine[Misrun[S, M, V, C], object, V, Output[M, V, C]]):
    """`Running(program)`, but for `fault`: it gives an event's messages in
    reverse; or it starts a subscription taken up again where its machine was
    dropped; or its outputs hold, always, the subscriptions held first, so
    `Changes` never asks for a second `Hold`.
    """

    program: Machine[S, M, V, C]
    fault: Fault

    @override
    def init(self) -> Misrun[S, M, V, C]:
        run = Running(self.program).init()
        return Misrun(run, {}, tuple(run.machines))

    @override
    def update(
        self, mis: Misrun[S, M, V, C], event: object
    ) -> Next[Misrun[S, M, V, C], Output[M, V, C]]:
        stepped = {s: m.step(event) for s, m in mis.run.machines.items()}
        given_by: dict[M, set[Subscription[M]]] = {}
        for subscription, (_, messages) in stepped.items():
            for message in messages:
                given_by.setdefault(message, set()).add(subscription)
        turns = list(given_by.items())
        if self.fault == "messages reversed":
            turns.reverse()
        state, held = mis.run.state, mis.run.machines.keys()
        held_throughout = set(held)
        outputs: list[Output[M, V, C]] = []
        for message, givers in turns:
            if givers.isdisjoint(held):
                continue
            state, output = step(self.program, state, message)
            outputs.append(output)
            held = output.subscriptions
            held_throughout.intersection_update(held)
        stepped_machines = {s: m for s, (m, _) in stepped.items()}
        kept = {**mis.kept, **stepped_machines}
        resumed = (
            kept
            if self.fault == "machine not reset"
            else {s: m for s, m in stepped_machines.items() if s in held_throughout}
        )
        run = Run(self.program, state, {s: resumed.get(s, s) for s in held})
        if self.fault == "hold dropped":
            outputs = [Output(o.caused, mis.first, o.view) for o in outputs]
        return Misrun(run, kept, mis.first), outputs

    @override
    def subscriptions(self, mis: Misrun[S, M, V, C]) -> Sequence[Subscription[M]]:
        return self.program.subscriptions(mis.run.state)

    @override
    def view(self, mis: Misrun[S, M, V, C]) -> V:
        return self.program.view(mis.run.state)


def on_disk(path: str) -> list[Record]:
    """The records of the spec's trace at `path`, read back."""
    (trace,) = (t for t in TRACES if t.path == SPEC / path)
    lines = trace.path.read_text(encoding="utf-8").splitlines()
    return [from_json(line, trace.known) for line in lines]


def first_unreproduced[S, M, V, C](
    program: Machine[S, M, V, C], fault: Fault, records: Sequence[Record]
) -> object:
    """The event of the first record `program`'s run with `fault` does not
    reproduce.
    """
    divergence = next(replay(Misrunning(program, fault), records))
    assert isinstance(divergence.record, Updated), divergence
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
            (HeldAgain(), "held-again/traces/a-tick-then-held-again.jsonl"),
            (
                HeldAgainWithinAnEvent(),
                "held-again/traces/held-again-within-an-event.jsonl",
            ),
        ],
        ids=["across two events", "within one"],
    )
    def it_names_a_run_that_starts_a_subscription_where_it_was_dropped(
        self, program: Machine[object, object, object, object], path: str
    ):
        assert first_unreproduced(program, "machine not reset", on_disk(path)) == Poke()

    def it_names_a_run_whose_output_drops_a_hold(self):
        records = on_disk("canvas/traces/run-pause-step.jsonl")

        assert first_unreproduced(canvas.CANVAS, "hold dropped", records) == (
            browser.KeyDown(browser.Key("r"))
        )
