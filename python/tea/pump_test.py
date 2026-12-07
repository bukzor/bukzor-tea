from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import Literal, override

import pytest

from .clock import Time
from .fixtures import (
    Poke,
    Tick,
    Tock,
    Twice,
    Witness,
    Witnessed,
    WitnessMessage,
    time,
)
from .host import Started
from .machine import Each, Machine, Next, Subscription
from .sampling import Sample, Sampled
from .testing import (
    DOUBLER,
    Double,
    Doubled,
    Given,
    Script,
    as_written_and_reference,
    recorded,
    run,
)


@dataclass(frozen=True)
class Switch(Machine[bool, Poke | Tick, bool]):
    """Each poke turns it on or off. It holds ticks only while it is on, and they
    change nothing. Its view is whether it is on.
    """

    @override
    def init(self) -> bool:
        return False

    @override
    def update(self, on: bool, message: Poke | Tick) -> Next[bool]:
        return (not on if isinstance(message, Poke) else on), ()

    @override
    def subscriptions(self, on: bool) -> Sequence[Each[Poke | Tick]]:
        return (Each(Poke), Each(Tick)) if on else (Each(Poke),)

    @override
    def view(self, on: bool) -> bool:
        return on


type Doubling = Literal["unstarted", "started"] | int
"""Not yet started; started, and waiting; or the first doubled."""


@dataclass(frozen=True)
class FirstDoubled(Machine[Doubling, Started | Doubled, int | None, Double]):
    """At the start it causes each of `ns` to be doubled, and keeps the first
    doubled. It holds the start until then, and `Doubled` from then until it
    has one. Its view is the first doubled, once it has one.
    """

    ns: tuple[int, ...]

    @override
    def init(self) -> Doubling:
        return "unstarted"

    @override
    def update(
        self, state: Doubling, message: Started | Doubled
    ) -> Next[Doubling, Double]:
        match message:
            case Started():
                return "started", tuple(Double(n) for n in self.ns)
            case Doubled(_, doubled):
                return doubled, ()

    @override
    def subscriptions(self, state: Doubling) -> Sequence[Each[Started | Doubled]]:
        match state:
            case "unstarted":
                return (Each(Started),)
            case "started":
                return (Each(Doubled),)
            case _:
                return ()

    @override
    def view(self, state: Doubling) -> int | None:
        return None if isinstance(state, str) else state


type PokedMessage = Sample[Time, Tick] | Sample[Time, Poke] | Poke
type PokedSeen = tuple[PokedMessage, ...]


@dataclass(frozen=True)
class TimesPokesOnceTicked(Machine[PokedSeen, PokedMessage, PokedSeen]):
    """It holds each poke, and the time at each tick; from its first message to
    its second poke, the time at each poke too. Its view is every message it
    was given.
    """

    @override
    def init(self) -> PokedSeen:
        return ()

    @override
    def update(self, seen: PokedSeen, message: PokedMessage) -> Next[PokedSeen]:
        return (*seen, message), ()

    @override
    def subscriptions(self, seen: PokedSeen) -> Sequence[Subscription[PokedMessage]]:
        holds = (Sampled(Time, at=Tick), Each(Poke))
        if seen and seen.count(Poke()) < 2:
            return (*holds, Sampled(Time, at=Poke))
        else:
            return holds

    @override
    def view(self, seen: PokedSeen) -> PokedSeen:
        return seen


type DoublingMessage = Sample[Time, Tick] | Poke | Doubled
type DoublingSeen = tuple[DoublingMessage, ...]


@dataclass(frozen=True)
class DoublesAtTick(Machine[DoublingSeen, DoublingMessage, DoublingSeen, Double]):
    """At the time at each tick it causes the tick's number to be doubled; once
    poked, it holds each doubled. Its view is every message it was given.
    """

    @override
    def init(self) -> DoublingSeen:
        return ()

    @override
    def update(
        self, seen: DoublingSeen, message: DoublingMessage
    ) -> Next[DoublingSeen, Double]:
        match message:
            case Sample(_, Tick(n)):
                return (*seen, message), (Double(n),)
            case _:
                return (*seen, message), ()

    @override
    def subscriptions(
        self, seen: DoublingSeen
    ) -> Sequence[Subscription[DoublingMessage]]:
        holds = (Sampled(Time, at=Tick), Each(Poke))
        return (*holds, Each(Doubled)) if Poke() in seen else holds

    @override
    def view(self, seen: DoublingSeen) -> DoublingSeen:
        return seen


@dataclass(frozen=True)
class UntilPoked(Witness):
    """A witness that holds the time at each tick only until it is poked."""

    @override
    def subscriptions(self, seen: Witnessed) -> Sequence[Subscription[WitnessMessage]]:
        return (Each(Poke),) if Poke() in seen else super().subscriptions(seen)


type CausingMessage = Tick | Sample[Time, Tick] | Doubled
type CausingSeen = tuple[CausingMessage, ...]


@dataclass(frozen=True)
class CausesThenHolds(Machine[CausingSeen, CausingMessage, CausingSeen, Double]):
    """It holds each tick and the time at each tick. At a tick it causes its
    number to be doubled; once given a sample, it holds each doubled too. Its
    view is every message it was given.
    """

    @override
    def init(self) -> CausingSeen:
        return ()

    @override
    def update(
        self, seen: CausingSeen, message: CausingMessage
    ) -> Next[CausingSeen, Double]:
        match message:
            case Tick(n):
                return (*seen, message), (Double(n),)
            case _:
                return (*seen, message), ()

    @override
    def subscriptions(
        self, seen: CausingSeen
    ) -> Sequence[Subscription[CausingMessage]]:
        holds = (Each(Tick), Sampled(Time, at=Tick))
        sampled = any(isinstance(m, Sample) for m in seen)
        return (*holds, Each(Doubled)) if sampled else holds

    @override
    def view(self, seen: CausingSeen) -> CausingSeen:
        return seen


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


TICKS_AND_POKES_TOGETHER: Script = (
    (100, (Tick(7), Poke(), Tick(8))),
    (200, (Poke(), Tick(9), Poke(), Tock(10))),
)

ON_THEN_OFF: Script = (
    (100, (Poke(),)),  # on
    (200, (Tick(1), Tick(2))),
    (300, (Poke(),)),  # off
    (400, (Tick(3),)),  # the source is not running, so no event
)


class DescribePump:
    def it_reconciles_only_what_changed(self):
        world = run(Switch(), ON_THEN_OFF)

        assert world.reconciled == [(Poke,), (Poke, Tick), (Poke,)]
        assert world.drawn == [False, True, False]

    def it_queues_a_result_behind_earlier_events(self):
        performed: list[object] = []

        script = ((0, (Poke(), Tick(7), Tick(8))),)
        world = run(DoublesAtTick(), script, recorded(DOUBLER, performed))

        assert performed == [Double(7), Double(8)]
        # Each doubled is a later event, behind the second tick.
        assert world.drawn[-1] == (
            Poke(),
            Sample(time(0), Tick(7)),
            Sample(time(0), Tick(8)),
            Doubled(7, 14),
            Doubled(8, 16),
        )

    def it_gives_a_program_no_event_of_a_class_it_no_longer_holds(self):
        world = run(FirstDoubled(ns=(1, 2)), (), DOUBLER)

        assert world.drawn == [None, 2]

    @pytest.mark.parametrize(
        ("both", "messages"),
        [
            pytest.param(
                lambda: as_written_and_reference(Witness(), TICKS_AND_POKES_TOGETHER),
                7,
                id="ticks and pokes together",
            ),
            pytest.param(
                lambda: as_written_and_reference(
                    UntilPoked(), TICKS_AND_POKES_TOGETHER
                ),
                4,
                id="a sample dropped at its turn",
            ),
            pytest.param(
                lambda: as_written_and_reference(Twice(), TICKS_AND_POKES_TOGETHER),
                7,
                id="each subscription held twice",
            ),
            pytest.param(
                lambda: as_written_and_reference(
                    TimesPokesOnceTicked(), ((100, (Tick(1), Poke(), Poke())),)
                ),
                4,
                id="a sample held or dropped by the message before",
            ),
            pytest.param(
                lambda: as_written_and_reference(
                    DoublesAtTick(), ((100, (Tick(1), Poke())),)
                ),
                3,
                id="a result given before it is held, held at its turn",
            ),
            pytest.param(
                lambda: as_written_and_reference(FirstDoubled(ns=(1, 2)), ()),
                2,
                id="a cause at the start",
            ),
            pytest.param(
                lambda: as_written_and_reference(
                    TimeAtEveryEvent(), TICKS_AND_POKES_TOGETHER
                ),
                8,
                id="a sample taken at every event, readings among them",
            ),
            pytest.param(
                lambda: as_written_and_reference(
                    CausesThenHolds(), ((100, (Tick(1),)),)
                ),
                3,
                id="a result held from a later message of the event that caused it",
            ),
        ],
    )
    def it_gives_the_program_what_its_reference_gives_it(
        self, both: Callable[[], tuple[Given, Given]], messages: int
    ):
        as_written, reference = both()

        assert len(as_written[0]) == messages
        assert as_written == reference

    def it_gives_the_program_otherwise_with_the_premise_of_the_relation_broken(
        self,
    ):
        as_written, reference = as_written_and_reference(
            TimeAtTickFromAReading(), TICKS_AND_POKES_TOGETHER
        )

        assert as_written != reference
