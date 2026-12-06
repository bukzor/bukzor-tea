"""A reading of a dense source taken at an event of another, `Sampled`, and its
meaning, the machine `Sampling`.
"""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Never, override

from .host import Read
from .machine import (
    Machine,
    Next,
    arguments_of,
    is_held,
    is_of,
    is_subscription,
    origin_of,
)


@dataclass(frozen=True)
class Sampled[Reading, At]:
    """A reading of a dense source, taken at an event. As a subscription it is
    named by both classes: `Sampled[Time, KeyDown]`, the time at each key-down.
    """

    reading: Reading
    at: At


def reading_and_at(
    subscription: object,
) -> tuple[type[object], type[object]] | None:
    """The classes a `Sampled` subscription reads and is read at; None for any
    other subscription.
    """
    if origin_of(subscription) is Sampled:
        reading, at = arguments_of(subscription)
        assert is_subscription(reading) and is_subscription(at), subscription
        return reading, at
    else:
        return None


@dataclass(frozen=True)
class Waiting:
    """An event, `at`, waiting for a reading of the dense source `source`."""

    source: type[object]
    at: object


@dataclass(frozen=True)
class SamplingState[State]:
    program_state: State
    held: tuple[object, ...]
    """What the program is yet to be given, in the order it arrived. Its first, if
    any, is `Waiting` for its reading.
    """


@dataclass(frozen=True)
class Sampling[State, Message, View, Caused = Never](
    Machine[SamplingState[State], object, View, Caused | Read]
):
    """`program`, its `Sampled` subscriptions taken by a machine that needs no
    help from its host: the meaning of `Sampled`.

    For each `Sampled[Reading, At]` the program holds, it holds `Reading` and
    `At`, and at each event of `At` it causes `Read(Reading)`. A reading goes to
    the first event waiting on its source, which is the earliest reading taken
    after that event happened. The program is then given `Sampled(reading,
    event)`. An event waiting is overtaken by nothing: whatever arrives behind it
    waits for it. Each is given only if the program holds it when its turn comes.

    A host may take `Sampled` subscriptions itself instead. This is the meaning
    it must keep: the same events, in the same order.
    """

    program: Machine[State, Message, View, Caused]

    @override
    def init(self) -> Next[SamplingState[State], Caused | Read]:
        program_state, caused = self.program.init()
        return SamplingState(program_state, held=()), caused

    @override
    def update(
        self, state: SamplingState[State], event: object
    ) -> Next[SamplingState[State], Caused | Read]:
        arrived = self.arrive(state.program_state, event)
        held = (*self.take(state.held, event), *arrived)
        reads = [Read(a.source) for a in arrived if isinstance(a, Waiting)]
        return self.give(SamplingState(state.program_state, held), reads)

    def take(self, held: tuple[object, ...], reading: object) -> tuple[object, ...]:
        """`held`, its first event waiting on `reading`'s source given the
        reading, if there is one.
        """
        for i, h in enumerate(held):
            if isinstance(h, Waiting) and is_of(reading, h.source):
                return (*held[:i], Sampled(reading, h.at), *held[i + 1 :])
        return held

    def arrive(self, program_state: State, event: object) -> Sequence[object]:
        """`event`, as itself if the program holds its class, and as an event
        waiting for each `Sampled` subscription the program holds at it.
        """
        arrived: list[object] = []
        for s in self.program.subscriptions(program_state):
            sampled = reading_and_at(s)
            if is_of(event, s):
                arrived.append(event)
            elif sampled is not None and is_of(event, sampled[1]):
                arrived.append(Waiting(sampled[0], event))
        return arrived

    def give(
        self, state: SamplingState[State], sent: Sequence[Caused | Read]
    ) -> Next[SamplingState[State], Caused | Read]:
        """The program given what it is owed, in order, up to the first event
        waiting; what it causes, after `sent`.
        """
        match state.held:
            case (first, *rest) if not isinstance(first, Waiting):
                program_state = state.program_state
                if is_held(first, self.program.subscriptions(program_state)):
                    program_state, caused = self.program.update(program_state, first)
                else:
                    caused = ()  # dropped: the program no longer holds its class
                return self.give(
                    SamplingState(program_state, tuple(rest)), (*sent, *caused)
                )
            case _:
                return state, sent

    @override
    def subscriptions(self, state: SamplingState[State]) -> Sequence[type[object]]:
        """The program's, each `Sampled` subscription as its reading and its
        event, and the source of each event waiting; each once.
        """
        program_holds = self.program.subscriptions(state.program_state)
        holds = (c for s in program_holds for c in reading_and_at(s) or (s,))
        waited_on = (h.source for h in state.held if isinstance(h, Waiting))
        return tuple(dict.fromkeys((*holds, *waited_on)))

    @override
    def view(self, state: SamplingState[State]) -> View:
        return self.program.view(state.program_state)
