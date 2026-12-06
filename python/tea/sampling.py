"""A reading of a dense source taken at an event of another, `Sample`; the
subscription to such readings, `Sampled`; and its meaning, the machine
`Sampling`.
"""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Never, override

from .host import Read
from .machine import Each, Machine, Next, Subscription, held


@dataclass(frozen=True)
class Sample[Reading, At]:
    """A reading of a dense source, taken at an event."""

    reading: Reading
    at: At


@dataclass(frozen=True)
class Sampled[Reading = object, At = object](Subscription[Sample[Reading, At]]):
    """A reading of the dense source `source`, taken at each event of the class
    `at`: `Sampled(Time, at=KeyDown)`, the time at each key-down.
    """

    source: type[Reading]
    at: type[At]

    @override
    def match(self, event: object) -> Sample[Reading, At] | None:
        match event:
            # `object() as`: each field typed `object`, not unknown, so that
            # `isinstance` narrows it
            case Sample(object() as reading, object() as at) if isinstance(
                reading, self.source
            ) and isinstance(at, self.at):
                return Sample(reading, at)
            case _:
                return None


def taken(subscription: Subscription[object]) -> tuple[Each[object], ...]:
    """What `Sampling` holds for `subscription`: a `Sampled`'s source and the
    class it is taken at, and an `Each` as itself.
    """
    match subscription:
        case Sampled(source, at):
            return Each(source), Each(at)
        case Each() as each:
            return (each,)
        case _:
            raise AssertionError(subscription)


@dataclass(frozen=True)
class Waiting:
    """An event, `at`, waiting for a reading of the dense source `source`."""

    source: type[object]
    at: object


def waiting_at(subscription: Subscription[object], event: object) -> Waiting | None:
    """`event`, waiting for a reading, if `subscription` is a `Sampled` taken at
    it.
    """
    match subscription:
        case Sampled(source, at) if isinstance(event, at):
            return Waiting(source, event)
        case _:
            return None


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

    For each `Sampled(source, at)` the program holds, it holds each event of
    `source` and of `at`, and at each event of `at` it causes `Read(source)`. A
    reading goes to the first event waiting on its source, which is the earliest
    reading taken after that event happened. The program is then given
    `Sample(reading, event)`. An event waiting is overtaken by nothing: whatever
    arrives behind it waits for it. Each is given only if the program holds it
    when its turn comes.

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
            if isinstance(h, Waiting) and isinstance(reading, h.source):
                return (*held[:i], Sample(reading, h.at), *held[i + 1 :])
        return held

    def arrive(self, program_state: State, event: object) -> Sequence[object]:
        """`event`, if a subscription of the program's matches it, and an event
        waiting for each `Sampled` taken at it; each once, however many of the
        program's subscriptions ask for it.
        """
        arrived: list[object] = []
        for s in self.program.subscriptions(program_state):
            arrival = event if s.match(event) is not None else waiting_at(s, event)
            if arrival is not None and arrival not in arrived:
                arrived.append(arrival)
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
                message = held(first, self.program.subscriptions(program_state))
                if message is not None:
                    program_state, caused = self.program.update(program_state, message)
                else:
                    caused = ()  # dropped: the program no longer holds it
                return self.give(
                    SamplingState(program_state, tuple(rest)), (*sent, *caused)
                )
            case _:
                return state, sent

    @override
    def subscriptions(self, state: SamplingState[State]) -> Sequence[Each[object]]:
        """The program's, each `Sampled` as its source and the class it is taken
        at, and the source of each event waiting; each once.
        """
        program_holds = self.program.subscriptions(state.program_state)
        holds = (c for s in program_holds for c in taken(s))
        waited_on = (Each(h.source) for h in state.held if isinstance(h, Waiting))
        return tuple(dict.fromkeys((*holds, *waited_on)))

    @override
    def view(self, state: SamplingState[State]) -> View:
        return self.program.view(state.program_state)
