"""A subscription that reads a dense source at each event of another, `Sampled`,
and its meaning, the machine `Sampling`.
"""

from collections.abc import Sequence
from dataclasses import dataclass, replace
from typing import Never, TypeIs, override

from . import host
from .machine import Machine, Next, is_message_by_assumption


@dataclass(frozen=True)
class Sample[Reading, Value]:
    """What a `Sampled` gives: the reading taken, and the value of the event it
    was taken at.
    """

    reading: Reading
    at: Value


@dataclass(frozen=True)
class Sampled[Reading, Value](host.Subscription[Sample[Reading, Value]]):
    """`source`, read at each event of `at`.

    `source` is dense, as `Time` is: it gives an event only when read, and gives
    it at once.
    """

    source: host.Subscription[Reading]
    at: host.Subscription[Value]


def is_sampled(
    subscription: host.Subscription[object],
) -> TypeIs[Sampled[object, object]]:
    return isinstance(subscription, Sampled)


@dataclass(frozen=True)
class Waiting:
    """An event of a `Sampled`'s `at`, waiting for its reading."""

    sampled: Sampled[object, object]
    at: object  # the value the event gave


@dataclass(frozen=True)
class SamplingState[State, Message]:
    program_state: State
    held: tuple[Message | Waiting, ...]
    """What the program is yet to be given, in the order it arrived. Its first, if
    any, is waiting for its reading.
    """


@dataclass(frozen=True)
class Sampling[State, Message, View, Command: host.Command = Never](
    Machine[SamplingState[State, Message], host.Event, View, Command | host.Read]
):
    """`program`, its `Sampled` subscriptions taken by a machine that needs no
    help from its host: the meaning of `Sampled`.

    For each `Sampled(source, at)` the program holds, it holds `at` and `source`,
    and at each event of `at` it reads `source`. A reading goes to the first
    event waiting on its source, which is the earliest reading taken after that
    event happened. The program is then given one event of the `Sampled`, whose
    value is a `Sample`: the reading, and the event's value. An event waiting is
    overtaken by nothing: whatever arrives behind it waits for it.

    A host may take `Sampled` subscriptions itself instead. This is the meaning
    it must keep: the same events, in the same order.
    """

    program: Machine[State, Message, View, Command]

    @override
    def init(self) -> Next[SamplingState[State, Message], Command | host.Read]:
        program_state, commands = self.program.init()
        return SamplingState(program_state, held=()), commands

    @override
    def update(
        self, state: SamplingState[State, Message], event: host.Event
    ) -> Next[SamplingState[State, Message], Command | host.Read]:
        arrived = self.arrive(state.program_state, event)
        held = (*self.take(state.held, event), *arrived)
        reads = [host.Read(a.sampled.source) for a in arrived if isinstance(a, Waiting)]
        return self.give(replace(state, held=held), reads)

    def take(
        self, held: tuple[Message | Waiting, ...], reading: host.Event
    ) -> tuple[Message | Waiting, ...]:
        """`held`, its first event waiting on `reading`'s source given the
        reading, if there is one.
        """
        for i, h in enumerate(held):
            if isinstance(h, Waiting) and h.sampled.source == reading.subscription:
                taken = host.Event(h.sampled, Sample(reading.value, h.at))
                assert is_message_by_assumption(taken, self.program), taken
                return (*held[:i], taken, *held[i + 1 :])
        return held

    def arrive(
        self, program_state: State, event: host.Event
    ) -> Sequence[Message | Waiting]:
        """`event`, as itself if the program holds its subscription, and as an
        event waiting for each `Sampled` the program holds at it.
        """
        arrived: list[Message | Waiting] = []
        for s in self.program.subscriptions(program_state):
            if s == event.subscription:
                assert is_message_by_assumption(event, self.program), event
                arrived.append(event)
            elif is_sampled(s) and s.at == event.subscription:
                arrived.append(Waiting(s, event.value))
        return arrived

    def give(
        self,
        state: SamplingState[State, Message],
        sent: Sequence[Command | host.Read],
    ) -> Next[SamplingState[State, Message], Command | host.Read]:
        """The program given what it is owed, in order, up to the first event
        waiting; its commands sent after `sent`.
        """
        match state.held:
            case (first, *rest) if not isinstance(first, Waiting):
                program_state, commands = self.program.update(
                    state.program_state, first
                )
                return self.give(
                    SamplingState(program_state, tuple(rest)), (*sent, *commands)
                )
            case _:
                return state, sent

    @override
    def subscriptions(
        self, state: SamplingState[State, Message]
    ) -> Sequence[host.Subscription[object]]:
        """The program's, each `Sampled` as its `at` and its `source`, each once."""
        return tuple(
            dict.fromkeys(
                held
                for s in self.program.subscriptions(state.program_state)
                for held in ((s.at, s.source) if is_sampled(s) else (s,))
            )
        )

    @override
    def view(self, state: SamplingState[State, Message]) -> View:
        return self.program.view(state.program_state)
