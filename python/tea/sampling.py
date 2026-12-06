"""A reading of a dense source taken at an event of another, `Sampled`, and its
meaning, the machine `Sampling`.
"""

from collections.abc import Sequence
from dataclasses import dataclass, replace
from typing import Never, TypeIs, override

from .host import Read, arguments_of, is_held, is_of, is_subscription, origin_of
from .machine import Machine, Next


@dataclass(frozen=True)
class Sampled[Reading, At]:
    """A reading of a dense source, taken at an event. As a subscription it is
    named by both classes: `Sampled[Time, KeyDown]`, the time at each key-down.
    """

    reading: Reading
    at: At


def trigger_and_source(
    subscription: object,
) -> tuple[type[object], type[object]] | None:
    """The classes a `Sampled` subscription is read at and reads; None for any
    other subscription.
    """
    if origin_of(subscription) is Sampled:
        source, at = arguments_of(subscription)
        assert is_subscription(source) and is_subscription(at), subscription
        return at, source
    else:
        return None


@dataclass(frozen=True)
class Waiting[Message]:
    """An event of a `Sampled` subscription's trigger, `at`, waiting for its
    reading.
    """

    subscription: type[Message]
    source: type[object]
    at: object


def is_waiting[Message](
    held: Message | Waiting[Message],
) -> TypeIs[Waiting[Message]]:
    return isinstance(held, Waiting)


@dataclass(frozen=True)
class SamplingState[State, Message]:
    program_state: State
    held: tuple[Message | Waiting[Message], ...]
    """What the program is yet to be given, in the order it arrived. Its first, if
    any, is waiting for its reading.
    """


@dataclass(frozen=True)
class Sampling[State, Message, View, Caused = Never](
    Machine[SamplingState[State, Message], object, View, Caused | Read]
):
    """`program`, its `Sampled` subscriptions taken by a machine that needs no
    help from its host: the meaning of `Sampled`.

    For each `Sampled[Source, At]` the program holds, it holds `At` and `Source`,
    and at each event of `At` it causes `Read(Source)`. A reading goes to the
    first event waiting on its source, which is the earliest reading taken after
    that event happened. The program is then given `Sampled(reading, event)`. An
    event waiting is overtaken by nothing: whatever arrives behind it waits for
    it.

    A host may take `Sampled` subscriptions itself instead. This is the meaning
    it must keep: the same events, in the same order.
    """

    program: Machine[State, Message, View, Caused]

    @override
    def init(self) -> Next[SamplingState[State, Message], Caused | Read]:
        program_state, caused = self.program.init()
        return SamplingState(program_state, held=()), caused

    @override
    def update(
        self, state: SamplingState[State, Message], event: object
    ) -> Next[SamplingState[State, Message], Caused | Read]:
        arrived = self.arrive(state.program_state, event)
        held = (*self.take(state.held, event), *arrived)
        reads = [Read(a.source) for a in arrived if is_waiting(a)]
        return self.give(replace(state, held=held), reads)

    def take(
        self, held: tuple[Message | Waiting[Message], ...], reading: object
    ) -> tuple[Message | Waiting[Message], ...]:
        """`held`, its first event waiting on `reading`'s source given the
        reading, if there is one.
        """
        for i, h in enumerate(held):
            if is_waiting(h) and is_of(reading, h.source):
                taken = Sampled(reading, h.at)
                assert is_held(taken, (h.subscription,)), taken
                return (*held[:i], taken, *held[i + 1 :])
        return held

    def arrive(
        self, program_state: State, event: object
    ) -> Sequence[Message | Waiting[Message]]:
        """`event`, as itself if the program holds its class, and as an event
        waiting for each `Sampled` subscription the program holds at it.
        """
        arrived: list[Message | Waiting[Message]] = []
        for s in self.program.subscriptions(program_state):
            sampled = trigger_and_source(s)
            if is_held(event, (s,)):
                arrived.append(event)
            elif sampled is not None and is_of(event, sampled[0]):
                arrived.append(Waiting(s, sampled[1], event))
        return arrived

    def give(
        self,
        state: SamplingState[State, Message],
        sent: Sequence[Caused | Read],
    ) -> Next[SamplingState[State, Message], Caused | Read]:
        """The program given what it is owed, in order, up to the first event
        waiting; what it causes, after `sent`.
        """
        match state.held:
            case (first, *rest) if not is_waiting(first):
                program_state, caused = self.program.update(state.program_state, first)
                return self.give(
                    SamplingState(program_state, tuple(rest)), (*sent, *caused)
                )
            case _:
                return state, sent

    @override
    def subscriptions(
        self, state: SamplingState[State, Message]
    ) -> Sequence[type[object]]:
        """The program's, each `Sampled` subscription as its trigger and its
        source, each once.
        """
        return tuple(
            dict.fromkeys(
                held
                for s in self.program.subscriptions(state.program_state)
                for held in trigger_and_source(s) or (s,)
            )
        )

    @override
    def view(self, state: SamplingState[State, Message]) -> View:
        return self.program.view(state.program_state)
