"""A run: a program with the mealy machine of each subscription it holds, as
one mealy machine over events, whose step is the program's turn at an event:
`spec/README.md`, "The pump", rules 2 and 5. Its numbered comments are those
rules. Pure: the queue, performing and failing are the pump's, in `tea/host/pump.py`.
"""

from collections.abc import Hashable, Mapping, Sequence
from dataclasses import dataclass
from typing import override

from .loop import Output, refuse_unless_values, step
from .machine import Machine, Mealy, Subscription, is_value, key


@dataclass(frozen=True)
class Run[State, Message, View, Caused](Mealy[Output[Message, View, Caused]]):
    """`program`, at `state`, and each subscription it holds there, by its key,
    with the mealy machine of that subscription at the state it has reached. At
    each event it gives the output of each call of `step` it makes, in order.
    """

    program: Machine[State, Message, View, Caused]
    state: State
    machines: Mapping[Hashable, tuple[Subscription[Message], Mealy[Message]]]

    @override
    def step(
        self, event: object
    ) -> tuple[
        Run[State, Message, View, Caused], Sequence[Output[Message, View, Caused]]
    ]:
        # 2. Step the machine of each subscription held. Give the program what
        # they give, each once by its key, in order: each only while a
        # subscription that gave it is still held.
        stepped = {k: m.step(event) for k, (_, m) in self.machines.items()}
        given_by: dict[Hashable, tuple[Message, set[Hashable]]] = {}
        for held_key, (_, messages) in stepped.items():
            for message in messages:
                assert is_value(message), (
                    f"{self.machines[held_key][0]!r} gave {message!r}, which is no "
                    "value: a message is counted once by its key, as a frozen "
                    "dataclass's instance is"
                )
                given_by.setdefault(key(message), (message, set()))[1].add(held_key)
        state = self.state
        held = {k: s for k, (s, _) in self.machines.items()}
        held_throughout = set(held)
        outputs: list[Output[Message, View, Caused]] = []
        for message, givers in given_by.values():
            if givers.isdisjoint(held):
                continue  # dropped: each subscription that gave it was dropped
            state, output = step(self.program, state, message)
            outputs.append(output)
            held = {key(s): s for s in output.subscriptions}
            held_throughout.intersection_update(held)

        # 5. Keep the machine of each subscription held at every call; start
        # the machine of each other held at its first state.
        machines = {
            k: (s, stepped[k][0] if k in held_throughout else s)
            for k, s in held.items()
        }
        return Run(self.program, state, machines), outputs


def begin[State, Message, View, Caused](
    program: Machine[State, Message, View, Caused],
) -> tuple[Run[State, Message, View, Caused], Output[Message, View, Caused]]:
    """`program` run from its first state, each subscription it holds at its
    machine's first state; and the output of that state, which caused nothing.
    """
    running = Running(program)
    run = running.init()
    return run, Output((), running.subscriptions(run), running.view(run))


@dataclass(frozen=True)
class Running[State, Message, View, Caused](
    Machine[
        Run[State, Message, View, Caused], object, View, Output[Message, View, Caused]
    ]
):
    """`program`'s run, as a tea machine: so a pump steps it as any machine, and
    a monitor wraps it as any machine. It begins at the program's first state,
    each subscription held there at its machine's first state. At each event it
    is given, it gives the output of each call of `step` it made. It holds and
    shows what the program holds and shows at the state its run has reached.
    """

    program: Machine[State, Message, View, Caused]

    @override
    def init(self) -> Run[State, Message, View, Caused]:
        state = self.program.init()
        held = self.program.subscriptions(state)
        refuse_unless_values(held)
        return Run(self.program, state, {key(s): (s, s) for s in held})

    @override
    def update(
        self, run: Run[State, Message, View, Caused], event: object
    ) -> tuple[
        Run[State, Message, View, Caused], Sequence[Output[Message, View, Caused]]
    ]:
        return run.step(event)

    @override
    def subscriptions(
        self, run: Run[State, Message, View, Caused]
    ) -> Sequence[Subscription[Message]]:
        return self.program.subscriptions(run.state)

    @override
    def view(self, run: Run[State, Message, View, Caused]) -> View:
        return self.program.view(run.state)
