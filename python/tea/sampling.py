"""A reading of a dense source taken at an event of another, `Sample`; the
subscription to such readings, `Sampled`; and its mealy machine.
"""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Never, override

from .host import Read
from .machine import Each, Machine, Mealy, Next, Source, Subscription, held


@dataclass(frozen=True)
class Sample[Reading, At]:
    """A reading of a dense source, taken at an event."""

    reading: Reading
    at: At


@dataclass(frozen=True)
class Sampled[Reading = object, At = object](Subscription[Sample[Reading, At]]):
    """A reading of the dense source `source`, taken at each event of the class
    `at`: `Sampled(Time, at=KeyDown)`, the time at each key-down.

    Its mealy machine is stepped at each reading and each event of `at`, and
    at each event of `at` gives the latest reading, taken at it. At its first
    state it has seen no reading, and gives nothing.
    """

    source: type[Reading]
    at: type[At]

    @property
    @override
    def sources(self) -> Sequence[Source]:
        return (self.source, self.at)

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

    @override
    def step(
        self, event: object
    ) -> tuple[Mealy[Sample[Reading, At]], Sequence[Sample[Reading, At]]]:
        if isinstance(event, self.source):
            return Latest(self, event), ()
        else:
            return self, ()


@dataclass(frozen=True)
class Latest[Reading, At](Mealy[Sample[Reading, At]]):
    """The mealy machine of `sampled` once it has seen a reading: `reading`, the
    latest.
    """

    sampled: Sampled[Reading, At]
    reading: Reading

    @override
    def step(
        self, event: object
    ) -> tuple["Latest[Reading, At]", Sequence[Sample[Reading, At]]]:
        if isinstance(event, self.sampled.source):
            return Latest(self.sampled, event), ()
        elif isinstance(event, self.sampled.at):
            return self, (Sample(self.reading, event),)
        else:
            return self, ()


@dataclass(frozen=True)
class Waiting:
    """An event, `at`, waiting for a reading of the dense source `source`."""

    source: type[object]
    at: object


def arrivals(
    subscriptions: Sequence[Subscription[object]], event: object
) -> Sequence[object]:
    """`event`, if one of `subscriptions` matches it, and an event waiting for a
    reading for each `Sampled` among them taken at it; each once, however many
    of them ask for it, in the order of the first that does.
    """
    arrived: list[object] = []
    for s in subscriptions:
        match s:
            case _ if s.match(event) is not None:
                arrival = event
            case Sampled(source, at) if isinstance(event, at):
                arrival = Waiting(source, event)
            case _:
                continue
        if arrival not in arrived:
            arrived.append(arrival)
    return arrived


def served(subscriptions: Sequence[Subscription[object]]) -> tuple[Each[object], ...]:
    """What a host runs for `subscriptions`: each `Sampled` as its source and the
    class it is taken at, and each `Each` as itself; each once.
    """
    each: list[Each[object]] = []
    for s in subscriptions:
        match s:
            case Sampled(source, at):
                each += (Each(source), Each(at))
            case Each():
                each.append(s)
            case _:
                raise AssertionError(s)
    return tuple(dict.fromkeys(each))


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
    help from its host: the meaning of `Sampled`. A program is run as it is
    written; this is the reference the pump is held to.

    For each `Sampled(source, at)` the program holds, it holds each event of
    `source` and of `at`, and at each event of `at` it causes `Read(source)`. A
    reading goes to the first event waiting on its source, which is the earliest
    reading taken after that event happened. The program is then given
    `Sample(reading, event)`. An event waiting is overtaken by nothing: whatever
    arrives behind it waits for it. Each is given only if the program holds it
    when its turn comes.

    The relation. Run a program on one pump as it is written, and
    `Sampling(program)` on another, their hosts giving the same events, and
    answering each `Read` at once with a reading that stays the same while the
    pump drains. Then the program is given the same messages, in the same
    order, in the same states, except where a message newly makes it hold
    - an event that arrived here while another waited for its reading, before
      that message was given: here such an event is judged also by what the
      program held when it arrived; or
    - the result of something an earlier message given at the same reading
      caused: here what they cause is performed only once all are given.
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
        arrived = arrivals(self.program.subscriptions(state.program_state), event)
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
        waited_on = (Each(h.source) for h in state.held if isinstance(h, Waiting))
        return tuple(dict.fromkeys((*served(program_holds), *waited_on)))

    @override
    def view(self, state: SamplingState[State]) -> View:
        return self.program.view(state.program_state)
