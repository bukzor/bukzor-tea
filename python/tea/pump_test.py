from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import Literal, override

import pytest

from .clock import Time
from .fixtures import (
    DOUBLER,
    Counter,
    Double,
    Doubled,
    Poke,
    Tick,
    Tock,
    Twice,
    Witness,
    Witnessed,
    WitnessMessage,
    time,
)
from .host import Give, Host, Performer, Started
from .machine import Each, Machine, Next, Subscription
from .pump import Failed, Hold, Show
from .sampling import Sample, Sampled
from .testing import Script, World, given, run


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


type EveryMessage = Time | Started | Poke | Doubled


@dataclass(frozen=True)
class DoublesAtPoke(Machine[Seen, EveryMessage, Seen, Double]):
    """It holds each reading of the time, the start, each poke and each doubled.
    At a poke it causes one to be doubled. Its view is every message it was
    given.
    """

    @override
    def init(self) -> Seen:
        return ()

    @override
    def update(self, seen: Seen, message: EveryMessage) -> Next[Seen, Double]:
        return (*seen, message), (Double(1),) if isinstance(message, Poke) else ()

    @override
    def subscriptions(self, seen: Seen) -> Sequence[Each[EveryMessage]]:
        return (Each(Time), Each(Started), Each(Poke), Each(Doubled))

    @override
    def view(self, seen: Seen) -> Seen:
        return seen


@dataclass(frozen=True)
class Look:
    """That what is shown be looked at. Its result is a `Looked`."""


@dataclass(frozen=True)
class Looked:
    """What was shown, when it was looked at."""

    shown: object


@dataclass(frozen=True)
class Ring:
    """That the bell be rung. Its source gives `Rang`, if it runs."""


@dataclass(frozen=True)
class Rang:
    """The bell rang."""


type LookingMessage = Poke | Looked | Rang


@dataclass(frozen=True)
class LooksAndRingsAtAPoke(Machine[Seen, LookingMessage, Seen, Look | Ring]):
    """At a poke it causes a look and a ring; once poked, it holds the bell. Its
    view is every message it was given.
    """

    @override
    def init(self) -> Seen:
        return ()

    @override
    def update(self, seen: Seen, message: LookingMessage) -> Next[Seen, Look | Ring]:
        return (*seen, message), (Look(), Ring()) if isinstance(message, Poke) else ()

    @override
    def subscriptions(self, seen: Seen) -> Sequence[Each[LookingMessage]]:
        if Poke() in seen:
            return (Each(Poke), Each(Looked), Each(Rang))
        else:
            return (Each(Poke), Each(Looked))

    @override
    def view(self, seen: Seen) -> Seen:
        return seen


@dataclass
class Screen:
    """A host module: a screen, which draws each view, and is looked at."""

    shown: Seen = ()

    def show(self, show: Show[Seen], _give: Give) -> None:
        self.shown = show.view

    def look(self, _look: Look, give: Give) -> None:
        give(Looked(self.shown))


@dataclass
class FlakyScreen:
    """A host module: a screen that fails once, at the first view after its
    first.
    """

    failed: bool = False

    def show(self, show: Show[int], _give: Give) -> None:
        if show.view != 0 and not self.failed:
            self.failed = True
            raise RuntimeError("the screen failed once")


@dataclass
class Bell:
    """A host module: a bell, which rings only while its source runs."""

    runs: bool = False

    def hold(self, hold: Hold, _give: Give) -> None:
        self.runs = Rang in hold.sources

    def ring(self, _ring: Ring, give: Give) -> None:
        if self.runs:
            give(Rang())


TICKS_AND_POKES_TOGETHER: Script = (
    (100, (Tick(7), Poke(), Tick(8))),
    (200, (Poke(), Tick(9), Poke(), Tock(10))),
)

ON_THEN_OFF: Script = (
    (100, (Poke(),)),  # on
    (200, (Tick(1), Tick(2))),
    (300, (Poke(),)),  # off
    (400, (Tick(3),)),  # no subscription held gives a tick, so dropped
)


class DescribePump:
    def it_causes_hold_and_show_only_when_what_they_name_changes(self):
        world = run(Switch(), ON_THEN_OFF)

        assert world.held == [(Poke,), (Poke, Tick), (Poke,)]
        assert world.shown == [False, True, False]

    def it_causes_no_hold_when_the_subscriptions_change_but_not_their_sources(self):
        world = run(
            TimesPokesOnceTicked(), ((100, (Tick(1),)), (200, (Poke(), Poke())))
        )

        assert world.held == [(Time, Tick, Poke)]

    def it_queues_a_result_behind_earlier_events(self):
        performed: list[object] = []

        script = ((0, (Poke(), Tick(7), Tick(8))),)
        records = Performer(Double, lambda caused, _: performed.append(caused))
        world = run(DoublesAtTick(), script, DOUBLER + records)

        assert performed == [Double(7), Double(8)]
        # Each doubled is a later event, behind the second tick.
        assert world.shown[-1] == (
            Poke(),
            Sample(time(0), Tick(7)),
            Sample(time(0), Tick(8)),
            Doubled(7, 14),
            Doubled(8, 16),
        )

    def it_brings_the_world_to_a_calls_levels_before_it_performs_what_it_caused(
        self,
    ):
        screen, bell = Screen(), Bell()
        modules = (
            Performer[Show[Seen]](Show, screen.show)
            + Performer(Look, screen.look)
            + Performer(Hold, bell.hold)
            + Performer(Ring, bell.ring)
        )

        world = run(LooksAndRingsAtAPoke(), ((0, (Poke(),)),), modules)

        # The look sees what the poke's call shows; the ring, the bell it holds.
        assert world.shown[-1] == (Poke(), Looked((Poke(),)), Rang())

    def it_takes_nothing_once_a_drain_has_raised_and_says_so(self):
        world = World[int]()
        screen = Performer[Show[int]](Show, FlakyScreen().show)
        host = Host(Counter(by=1), world.performer + screen)

        with pytest.raises(RuntimeError, match="the screen failed once") as first:
            host.give(Tick(1))
        with pytest.raises(Failed) as later:
            host.give(Tick(2))

        assert later.value.__cause__ is first.value
        assert world.shown == [0, 1]

    def it_gives_a_program_no_event_of_a_class_it_no_longer_holds(self):
        world = run(FirstDoubled(ns=(1, 2)), (), DOUBLER)

        assert world.shown == [None, 2]

    @pytest.mark.parametrize(
        ("given", "messages"),
        [
            pytest.param(
                lambda: given(Witness(), TICKS_AND_POKES_TOGETHER),
                [
                    *(Sample(time(100), Tick(7)), Poke(), Sample(time(100), Tick(8))),
                    *(Poke(), Sample(time(200), Tick(9)), Poke()),
                    Sample(time(200), Tock(10)),
                ],
                id="ticks and pokes together",
            ),
            pytest.param(
                lambda: given(UntilPoked(), TICKS_AND_POKES_TOGETHER),
                [Sample(time(100), Tick(7)), Poke(), Poke(), Poke()],
                id="a sample dropped at its turn",
            ),
            pytest.param(
                lambda: given(TimeAtEveryEventOnceTicked(), ((100, (Tick(1),)),)),
                [Tick(1)],
                id="a sample dropped at its turn, though one taken up then gives it",
            ),
            pytest.param(
                lambda: given(Twice(), TICKS_AND_POKES_TOGETHER),
                [
                    *(Sample(time(100), Tick(7)), Poke(), Sample(time(100), Tick(8))),
                    *(Poke(), Sample(time(200), Tick(9)), Poke()),
                    Sample(time(200), Tock(10)),
                ],
                id="each subscription held twice",
            ),
            pytest.param(
                lambda: given(
                    TimesPokesOnceTicked(), ((100, (Tick(1),)), (200, (Poke(), Poke())))
                ),
                [Sample(time(100), Tick(1)), Poke(), Sample(time(200), Poke()), Poke()],
                id="a sample held or dropped by the message before",
            ),
            pytest.param(
                lambda: given(
                    TimesPokesOnceTicked(), ((100, (Tick(1), Poke(), Poke())),)
                ),
                [Sample(time(100), Tick(1)), Poke(), Sample(time(100), Poke()), Poke()],
                id="the same, its events given together",
            ),
            pytest.param(
                lambda: given(DoublesAtPoke(), ((100, (Poke(),)),)),
                [time(0), Started(), time(100), Poke(), time(100), Doubled(1, 2)],
                id="a reading just before every event: the start, an event, a result",
            ),
            pytest.param(
                lambda: given(DoublesAtTick(), ((100, (Tick(1), Poke())),)),
                [Sample(time(100), Tick(1)), Poke(), Doubled(1, 2)],
                id="a result given before it is held, held at its turn",
            ),
            pytest.param(
                lambda: given(FirstDoubled(ns=(1, 2)), ()),
                [Started(), Doubled(1, 2)],
                id="a cause at the start",
            ),
            pytest.param(
                lambda: given(TimeAtEveryEvent(), TICKS_AND_POKES_TOGETHER),
                [
                    Sample(time(0), Started()),
                    *(Sample(time(100), e) for e in (Tick(7), Poke(), Tick(8))),
                    *(Sample(time(200), e) for e in (Poke(), Tick(9), Poke())),
                    Sample(time(200), Tock(10)),
                ],
                id="a sample taken at every event, readings among them",
            ),
            pytest.param(
                lambda: given(CausesThenHolds(), ((100, (Tick(1),)),)),
                [Tick(1), Sample(time(100), Tick(1)), Doubled(1, 2)],
                id="a result held from a later message of the event that caused it",
            ),
        ],
    )
    def it_gives_the_program_each_message_its_subscriptions_give(
        self, given: Callable[[], list[object]], messages: list[object]
    ):
        assert given() == messages

    def it_starts_a_sampled_taken_up_at_a_reading_having_seen_none(self):
        messages = given(TimeAtTickFromAReading(), TICKS_AND_POKES_TOGETHER)

        # It holds the time at a tick only from a reading to its next message.
        # Taken up at the reading before `Started`, it sees the next: a sample.
        # Taken up at the reading just before a tick, it gives nothing there.
        assert messages == [
            *(time(0), time(100), Sample(time(100), Tick(7)), time(100), Poke()),
            *(time(100), time(200), Poke(), time(200), time(200), Poke()),
            time(200),
        ]
