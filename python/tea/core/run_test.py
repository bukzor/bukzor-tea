import re
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from typing import override

import pytest

from .clock import Time
from .fixtures import (
    Doubled,
    FirstDoubled,
    HeldAgainWithinAnEvent,
    Poke,
    Position,
    Tick,
    TimesPokesOnceTicked,
    Tock,
    Twice,
    Witness,
    Witnessed,
    WitnessMessage,
    time,
)
from .machine import Each, Machine, Next, Source, Subscription, key
from .run import begin
from .sampling import Sample, Sampled
from .started import Started


@dataclass(frozen=True)
class Keeping[State, Message, View, Caused](
    Machine[tuple[State, tuple[Message, ...]], Message, tuple[Message, ...], Caused]
):
    """`program`, unchanged, keeping each message it is given, in order, as its
    view: what a monitor would record, without the layer above the core.
    """

    program: Machine[State, Message, View, Caused]

    @override
    def init(self) -> tuple[State, tuple[Message, ...]]:
        return self.program.init(), ()

    @override
    def update(
        self, state: tuple[State, tuple[Message, ...]], message: Message
    ) -> Next[tuple[State, tuple[Message, ...]], Caused]:
        inner, kept = state
        inner, caused = self.program.update(inner, message)
        return (inner, (*kept, message)), caused

    @override
    def view(self, state: tuple[State, tuple[Message, ...]]) -> tuple[Message, ...]:
        return state[1]

    @override
    def subscriptions(
        self, state: tuple[State, tuple[Message, ...]]
    ) -> Sequence[Subscription[Message]]:
        return self.program.subscriptions(state[0])


def given_at[State, Message, View, Caused](
    program: Machine[State, Message, View, Caused], events: Iterable[object]
) -> list[Message]:
    """Each message `program` is given, in order, while its run steps at
    `events`.
    """
    run, _ = begin(Keeping(program))
    for event in events:
        run, _ = run.step(event)
    return list(run.state[1])


@dataclass(frozen=True)
class UntilPoked(Witness):
    """A witness that holds the time at each tick only until it is poked."""

    @override
    def subscriptions(self, seen: Witnessed) -> Sequence[Subscription[WitnessMessage]]:
        return (Each(Poke),) if Poke() in seen else super().subscriptions(seen)


type Seen = tuple[object, ...]


@dataclass(frozen=True)
class TimeAtEveryEvent(Machine[Seen, Sample[Time, object], Seen]):
    """It holds the time at every event. Its view is every message it was given."""

    @override
    def init(self) -> Seen:
        return ()

    @override
    def update(self, seen: Seen, message: Sample[Time, object]) -> Next[Seen]:
        return (*seen, message), ()

    @override
    def subscriptions(self, seen: Seen) -> Sequence[Sampled[Time, object]]:
        return (Sampled(Time, at=object),)

    @override
    def view(self, seen: Seen) -> Seen:
        return seen


@dataclass(frozen=True)
class TimeAtEveryEventOnceTicked(Machine[Seen, Tick | Sample[Time, object], Seen]):
    """It holds each tick and the time at each tick; once ticked, the time at
    every event instead. Its view is every message it was given.
    """

    @override
    def init(self) -> Seen:
        return ()

    @override
    def update(self, seen: Seen, message: Tick | Sample[Time, object]) -> Next[Seen]:
        return (*seen, message), ()

    @override
    def subscriptions(
        self, seen: Seen
    ) -> Sequence[Subscription[Tick | Sample[Time, object]]]:
        if seen:
            return (Sampled(Time, at=object),)
        else:
            return (Each(Tick), Sampled[Time, object](Time, at=Tick))

    @override
    def view(self, seen: Seen) -> Seen:
        return seen


type ReadingMessage = Time | Poke | Sample[Time, Tick]


@dataclass(frozen=True)
class TimeAtTickFromAReading(Machine[Seen, ReadingMessage, Seen]):
    """It holds each reading of the time and each poke; and the time at each
    tick while the last message it was given is a reading. Its view is every
    message it was given.
    """

    @override
    def init(self) -> Seen:
        return ()

    @override
    def update(self, seen: Seen, message: ReadingMessage) -> Next[Seen]:
        return (*seen, message), ()

    @override
    def subscriptions(self, seen: Seen) -> Sequence[Subscription[ReadingMessage]]:
        holds = (Each(Time), Each(Poke))
        if seen and isinstance(seen[-1], Time):
            return (*holds, Sampled(Time, at=Tick))
        else:
            return holds

    @override
    def view(self, seen: Seen) -> Seen:
        return seen


class HeldByHand(Subscription[Tick]):
    """A subscription of its own, a plain class: it compares by identity, so
    no two are equal. It gives nothing.
    """

    @property
    @override
    def sources(self) -> Sequence[Source]:
        return (Tick,)

    @override
    def step(self, event: object) -> tuple[HeldByHand, Sequence[Tick]]:
        return self, ()


@dataclass
class HeldUnfrozen(HeldByHand):
    """The same, a dataclass not frozen: it is not hashable."""


@dataclass(frozen=True)
class Batched(Subscription[list[Tick]]):
    """Each tick, as a batch of one: a list, which is no value."""

    @property
    @override
    def sources(self) -> Sequence[Source]:
        return (Tick,)

    @override
    def step(self, event: object) -> tuple[Batched, Sequence[list[Tick]]]:
        return self, ([event],) if isinstance(event, Tick) else ()


@dataclass(frozen=True)
class Holds[Message](Machine[None, Message, None]):
    """It holds `subscription`, and nothing else."""

    subscription: Subscription[Message]

    @override
    def init(self) -> None:
        return None

    @override
    def update(self, state: None, message: Message) -> Next[None]:
        return None, ()

    @override
    def subscriptions(self, state: None) -> Sequence[Subscription[Message]]:
        return (self.subscription,)

    @override
    def view(self, state: None) -> None:
        return None


@dataclass(frozen=True)
class Flag:
    """A flag, which may carry a boolean or any number."""

    value: bool | int | float


@dataclass(frozen=True)
class Gives(Subscription[Flag]):
    """At each poke it gives `flags`, in order."""

    flags: tuple[Flag, ...]

    @property
    @override
    def sources(self) -> Sequence[Source]:
        return (Poke,)

    @override
    def step(self, event: object) -> tuple[Gives, Sequence[Flag]]:
        return self, self.flags if isinstance(event, Poke) else ()


NAN = float("nan")

TICKS_AND_POKES_TOGETHER = (
    *(time(100), Tick(7), Poke(), Tick(8)),
    *(time(200), Poke(), Tick(9), Poke(), Tock(10)),
)


class DescribeRun:
    @pytest.mark.parametrize(
        ("program", "events", "messages"),
        [
            pytest.param(
                Witness(),
                TICKS_AND_POKES_TOGETHER,
                [
                    *(Sample(time(100), Tick(7)), Poke(), Sample(time(100), Tick(8))),
                    *(Poke(), Sample(time(200), Tick(9)), Poke()),
                    Sample(time(200), Tock(10)),
                ],
                id="ticks and pokes together",
            ),
            pytest.param(
                UntilPoked(),
                TICKS_AND_POKES_TOGETHER,
                [Sample(time(100), Tick(7)), Poke(), Poke(), Poke()],
                id="a sample dropped at its turn",
            ),
            pytest.param(
                TimeAtEveryEventOnceTicked(),
                (time(100), Tick(1)),
                [Tick(1)],
                id="a sample dropped at its turn, though one taken up then gives it",
            ),
            pytest.param(
                Twice(),
                TICKS_AND_POKES_TOGETHER,
                [
                    *(Sample(time(100), Tick(7)), Poke(), Sample(time(100), Tick(8))),
                    *(Poke(), Sample(time(200), Tick(9)), Poke()),
                    Sample(time(200), Tock(10)),
                ],
                id="each subscription held twice",
            ),
            pytest.param(
                TimesPokesOnceTicked(),
                (time(100), Tick(1), time(200), Poke(), Poke()),
                [Sample(time(100), Tick(1)), Poke(), Sample(time(200), Poke()), Poke()],
                id="a sample held or dropped by the message before",
            ),
            pytest.param(
                TimeAtEveryEvent(),
                (time(0), Started(), *TICKS_AND_POKES_TOGETHER),
                [
                    Sample(time(0), Started()),
                    *(Sample(time(100), e) for e in (Tick(7), Poke(), Tick(8))),
                    *(Sample(time(200), e) for e in (Poke(), Tick(9), Poke())),
                    Sample(time(200), Tock(10)),
                ],
                id="a sample taken at every event, readings among them",
            ),
            pytest.param(
                HeldAgainWithinAnEvent(),
                (Tick(1), Position(0), Poke()),
                [Position(0), Sample(Tick(1), Position(0))],
                id="a sample dropped and taken up again within an event, started again",
            ),
            pytest.param(
                HeldAgainWithinAnEvent(),
                (Tick(1), Position(0), Position(1)),
                [
                    *(Position(0), Sample(Tick(1), Position(0))),
                    *(Position(1), Sample(Tick(1), Position(1))),
                ],
                id="a sample held at every call of an event, kept",
            ),
            pytest.param(
                FirstDoubled(ns=(1, 2)),
                (Started(), Doubled(1, 2), Doubled(2, 4)),
                [Started(), Doubled(1, 2)],
                id="no event of a class it no longer holds",
            ),
        ],
    )
    def it_gives_the_program_each_message_its_subscriptions_give(
        self,
        program: Machine[object, object, object, object],
        events: Sequence[object],
        messages: list[object],
    ):
        assert given_at(program, events) == messages

    @pytest.mark.parametrize(
        ("flags", "messages"),
        [
            pytest.param((True, 1), (True, 1), id="True and then 1"),
            pytest.param((1.0, 1, 1.0), (1.0, 1), id="a float"),
            pytest.param((NAN, float("nan")), (NAN,), id="two nans"),
        ],
    )
    def it_gives_each_message_once_telling_classes_apart(
        self,
        flags: Sequence[bool | int | float],
        messages: Sequence[bool | int | float],
    ):
        given = given_at(Holds(Gives(tuple(map(Flag, flags)))), (Poke(),))

        assert key(given) == key(list(map(Flag, messages))), given

    def it_starts_a_sampled_taken_up_at_a_reading_having_seen_none(self):
        events = (
            *(time(0), Started()),
            *(time(100), Tick(7), time(100), Poke(), time(100), Tick(8)),
            *(time(200), Poke(), time(200), Tick(9), time(200), Poke()),
            *(time(200), Tock(10)),
        )

        # It holds the time at a tick only from a reading to its next message.
        # Taken up at the reading before `Started`, it sees the next: a sample.
        # Taken up at the reading just before a tick, it gives nothing there.
        assert given_at(TimeAtTickFromAReading(), events) == [
            *(time(0), time(100), Sample(time(100), Tick(7)), time(100), Poke()),
            *(time(100), time(200), Poke(), time(200), time(200), Poke()),
            time(200),
        ]

    @pytest.mark.parametrize(
        "subscription",
        [HeldByHand(), HeldUnfrozen()],
        ids=["by identity", "not hashable"],
    )
    def it_refuses_a_subscription_that_is_no_value(
        self, subscription: Subscription[Tick]
    ):
        with pytest.raises(AssertionError, match="is no value"):
            _ = begin(Holds(subscription))

    def it_refuses_a_message_that_is_no_value_naming_its_subscription(self):
        run, _ = begin(Holds(Batched()))

        with pytest.raises(AssertionError, match=re.escape("Batched() gave")):
            _ = run.step(Tick(1))
