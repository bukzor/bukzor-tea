"""The reference: a program run as the mealy machines of its subscriptions
define. It is what a subscription means, and what the pump is held to.
"""

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from typing import Never, override

from .loop import step
from .machine import Each, Machine, Mealy, Next, Subscription, sources_of


@dataclass(frozen=True)
class ReferenceState[State, Message]:
    program_state: State
    machines: Mapping[Subscription[Message], Mealy[Message]]
    """Each subscription the program holds, and its machine, at the state it has
    got to.
    """


@dataclass(frozen=True)
class Reference[State, Message, View, Caused = Never](
    Machine[ReferenceState[State, Message], object, View, Caused]
):
    """`program`, run as the mealy machines of its subscriptions define. It holds
    an `Each` of each source they name, and no other subscription.

    At each event, the machine of each subscription the program holds steps. The
    program is given what they give, in order, each once, by `step`: so each
    only if, at its turn, a subscription the program holds matches it. Then
    each subscription the program no longer holds is dropped with its machine,
    and each it newly holds starts at its first state.

    The relation. Run a program on one pump as it is written, and
    `Reference(program)` on another, their hosts giving the same events. Let
    each host leave out no reading of a dense source (`Time` says what one is)
    but those whose leaving-out changes nothing the machine of a subscription
    the program holds gives, and answer each `Read` as `Read` says. Let the
    program take up no `Sampled` of a dense source at a turn it is given one
    of that source's readings. Then the program is given the same messages, in
    the same order, in the same states, and shows the same view once the host
    has drained.

    Observed, not proven: the relation holds of a program that holds an `Each`
    of a dense source otherwise, or that causes `Read` itself.
    """

    program: Machine[State, Message, View, Caused]

    @override
    def init(self) -> ReferenceState[State, Message]:
        program_state = self.program.init()
        return ReferenceState(program_state, self.machines(program_state, {}))

    @override
    def update(
        self, state: ReferenceState[State, Message], event: object
    ) -> Next[ReferenceState[State, Message], Caused]:
        stepped = {s: m.step(event) for s, m in state.machines.items()}
        given = (m for _, messages in stepped.values() for m in messages)
        program_state, caused = state.program_state, list[Caused]()
        for message in dict.fromkeys(given):
            program_state, output = step(self.program, program_state, message)
            caused += output.caused
        machines = {s: machine for s, (machine, _) in stepped.items()}
        return ReferenceState(
            program_state, self.machines(program_state, machines)
        ), caused

    def machines(
        self, program_state: State, had: Mapping[Subscription[Message], Mealy[Message]]
    ) -> Mapping[Subscription[Message], Mealy[Message]]:
        """For each subscription the program holds in `program_state`, its
        machine: as it `had` it, or at its first state.
        """
        return {s: had.get(s, s) for s in self.program.subscriptions(program_state)}

    @override
    def subscriptions(
        self, state: ReferenceState[State, Message]
    ) -> Sequence[Each[object]]:
        return tuple(Each(source) for source in sources_of(state.machines))

    @override
    def view(self, state: ReferenceState[State, Message]) -> View:
        return self.program.view(state.program_state)
