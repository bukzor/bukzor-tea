"""A subscription that reads a command's outcome at each event of another,
`Sampled`, and its meaning, the machine `Sampling`.
"""

from collections.abc import Sequence
from dataclasses import dataclass, replace
from typing import Never, TypeIs, override

from . import host
from .machine import Machine, Next, is_message_by_assumption


@dataclass(frozen=True)
class Sample[Reading, Value]:
    """What a `Sampled` gives: what its command read, and the value of the
    event it was read at.
    """

    reading: Reading
    at: Value


@dataclass(frozen=True)
class Sampled[Reading, Value](host.Subscription[Sample[Reading, Value]]):
    """`what`, read at each event of `at`.

    `what` is a command its host answers at once, as it does `Now`. Commands
    answered at once are answered in the order sent, which is what matches each
    reply to its reading.
    """

    what: host.Command[Reading]
    at: host.Subscription[Value]


def is_sampled(
    subscription: host.Subscription[object],
) -> TypeIs[Sampled[object, object]]:
    return isinstance(subscription, Sampled)


type HostMessage = (
    host.Event[host.Subscription[object], object]
    | host.Reply[host.Command[object], object]
)
"""What a host gives a program: an event, or a reply."""


@dataclass(frozen=True)
class Pending:
    """A reading being taken: an event of a `Sampled`'s `at`, whose `what` is
    sent and not yet answered.
    """

    sampled: Sampled[object, object]
    at: object  # the value the event gave


@dataclass(frozen=True)
class SamplingState[State, Message]:
    program_state: State
    unanswered: tuple[host.Command[object] | Pending, ...]
    """Each command sent and not yet answered, in the order sent: the program's
    own, or the reading it was sent for.
    """
    held: tuple[Message | Pending, ...]
    """What the program is yet to be given, in the order it arrived. Its first, if
    any, is a reading not yet taken.
    """


@dataclass(frozen=True)
class Sampling[State, Message, View, Command: host.Command[object] = Never](
    Machine[SamplingState[State, Message], HostMessage, View, host.Command[object]]
):
    """`program`, its `Sampled` subscriptions taken by a machine that needs no
    help from its host: the meaning of `Sampled`.

    For each `Sampled(what, at)` the program holds, it holds `at`, and sends
    `what` at each of its events. When the reply comes, the program is given one
    event of the `Sampled`, whose value is a `Sample`: the reply's outcome, and
    the event's value. A reading being taken is overtaken by nothing: whatever arrives
    behind it waits for it.

    A host may take `Sampled` subscriptions itself instead. This is the meaning
    it must keep: the same events, in the same order.
    """

    program: Machine[State, Message, View, Command]

    @override
    def init(self) -> Next[SamplingState[State, Message], host.Command[object]]:
        program_state, commands = self.program.init()
        return SamplingState(program_state, tuple(commands), held=()), commands

    @override
    def update(
        self, state: SamplingState[State, Message], message: HostMessage
    ) -> Next[SamplingState[State, Message], host.Command[object]]:
        match message:
            case host.Event():
                state, sent = self.arrive(state, message)
            case host.Reply():
                state, sent = self.answer(state, message), ()
        return self.give(state, sent)

    def arrive(
        self,
        state: SamplingState[State, Message],
        event: host.Event[host.Subscription[object], object],
    ) -> Next[SamplingState[State, Message], host.Command[object]]:
        """`event` held, as itself if the program holds its subscription, and as
        a reading for each `Sampled` the program holds at it, whose `what` is
        sent.
        """
        arrived: list[Message | Pending] = []
        for s in self.program.subscriptions(state.program_state):
            if s == event.subscription:
                assert is_message_by_assumption(event, self.program), event
                arrived.append(event)
            elif is_sampled(s) and s.at == event.subscription:
                arrived.append(Pending(s, event.value))
        readings = [a for a in arrived if isinstance(a, Pending)]
        return (
            replace(
                state,
                unanswered=(*state.unanswered, *readings),
                held=(*state.held, *arrived),
            ),
            [r.sampled.what for r in readings],
        )

    def answer(
        self,
        state: SamplingState[State, Message],
        reply: host.Reply[host.Command[object], object],
    ) -> SamplingState[State, Message]:
        """`reply` given to the first it is owed to: the program, behind what it
        is yet to be given, or a reading, which is taken in its place.
        """
        sent = [
            o.sampled.what if isinstance(o, Pending) else o for o in state.unanswered
        ]
        i = sent.index(reply.command)
        owed = state.unanswered[i]
        unanswered = (*state.unanswered[:i], *state.unanswered[i + 1 :])
        if isinstance(owed, Pending):
            taken = host.Event(owed.sampled, Sample(reply.outcome, owed.at))
            assert is_message_by_assumption(taken, self.program), taken
            j = state.held.index(owed)
            held = (*state.held[:j], taken, *state.held[j + 1 :])
        else:
            assert is_message_by_assumption(reply, self.program), reply
            held = (*state.held, reply)
        return replace(state, unanswered=unanswered, held=held)

    def give(
        self, state: SamplingState[State, Message], sent: Sequence[host.Command[object]]
    ) -> Next[SamplingState[State, Message], host.Command[object]]:
        """The program given what it is owed, in order, up to the first reading
        not yet taken; its commands sent after `sent`.
        """
        match state.held:
            case (first, *rest) if not isinstance(first, Pending):
                program_state, commands = self.program.update(
                    state.program_state, first
                )
                return self.give(
                    SamplingState(
                        program_state, (*state.unanswered, *commands), tuple(rest)
                    ),
                    (*sent, *commands),
                )
            case _:
                return state, sent

    @override
    def subscriptions(
        self, state: SamplingState[State, Message]
    ) -> Sequence[host.Subscription[object]]:
        """The program's, each `Sampled` as its `at`, each once."""
        return tuple(
            dict.fromkeys(
                s.at if is_sampled(s) else s
                for s in self.program.subscriptions(state.program_state)
            )
        )

    @override
    def view(self, state: SamplingState[State, Message]) -> View:
        return self.program.view(state.program_state)
