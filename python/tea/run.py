"""A run: a program with the mealy machine of each subscription it holds, as
one mealy machine over events, whose step is the program's turn at an event:
`spec/README.md`, "The pump", rules 2 and 5. Its numbered comments are those
rules. Pure: the queue, performing and failing are the pump's, in `pump.py`.
"""

from collections.abc import Collection, Mapping, Sequence
from dataclasses import dataclass
from typing import override

from .loop import Output, step
from .machine import Machine, Mealy, Subscription, is_value


@dataclass(frozen=True)
class Run[State, Message, View, Caused](Mealy[Output[Message, View, Caused]]):
    """`program`, at `state`, and the mealy machine of each subscription it
    holds there, each at the state it has reached. At each event it gives the
    output of each call of `step` it makes, in order.
    """

    program: Machine[State, Message, View, Caused]
    state: State
    machines: Mapping[Subscription[Message], Mealy[Message]]

    @override
    def step(
        self, event: object
    ) -> tuple[
        Run[State, Message, View, Caused], Sequence[Output[Message, View, Caused]]
    ]:
        # 2. Step the machine of each subscription held. Give the program what
        # they give, each once, in order: each only while a subscription that
        # gave it is still held.
        stepped = {s: m.step(event) for s, m in self.machines.items()}
        given_by: dict[Message, set[Subscription[Message]]] = {}
        for subscription, (_, messages) in stepped.items():
            for message in messages:
                assert is_value(message), (
                    f"{subscription!r} gave {message!r}, which is no value: a "
                    "message is counted once by `==` and hashing, as a frozen "
                    "dataclass's instance is"
                )
                given_by.setdefault(message, set()).add(subscription)
        state = self.state
        held: Collection[Subscription[Message]] = self.machines.keys()
        outputs: list[Output[Message, View, Caused]] = []
        for message, givers in given_by.items():
            if givers.isdisjoint(held):
                continue  # dropped: each subscription that gave it was dropped
            state, output = step(self.program, state, message)
            outputs.append(output)
            held = output.subscriptions

        # 5. Keep the machine of each subscription still held; start the
        # machine of each newly held at its first state.
        next_machine = {s: machine for s, (machine, _) in stepped.items()}
        machines = {s: next_machine.get(s, s) for s in held}
        return Run(self.program, state, machines), outputs


def begin[State, Message, View, Caused](
    program: Machine[State, Message, View, Caused],
) -> tuple[Run[State, Message, View, Caused], Output[Message, View, Caused]]:
    """`program` run from its first state, each subscription it holds at its
    machine's first state; and the output of that state, which caused nothing.
    """
    state = program.init()
    first = Output[Message, View, Caused](
        (), program.subscriptions(state), program.view(state)
    )
    return Run(program, state, {s: s for s in first.subscriptions}), first
