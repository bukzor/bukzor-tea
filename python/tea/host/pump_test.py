import re
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import override

import pytest

from ..core.core import (
    Each,
    Give,
    Hold,
    Machine,
    Next,
    Running,
    Sample,
    Sampled,
    Show,
    Started,
    Subscription,
    Time,
)
from ..core.fixtures import Counter, Double, Doubled, FirstDoubled, Poke, Tick, time
from ..record.record import Monitor, Record, Updated, monitoring
from .fixtures import DOUBLER
from .hosting import NOBODY, Host, Performer, Read, SyncPerformer
from .pump import Failed
from .testing import World, given, play, run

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


type EveryMessage = Started | Poke | Doubled


@dataclass(frozen=True)
class DoublesAtPoke(Machine[Seen, EveryMessage, Seen, Double]):
    """It holds the start, each poke and each doubled. At a poke it causes one
    to be doubled. Its view is every message it was given.
    """

    @override
    def init(self) -> Seen:
        return ()

    @override
    def update(self, seen: Seen, message: EveryMessage) -> Next[Seen, Double]:
        return (*seen, message), (Double(1),) if isinstance(message, Poke) else ()

    @override
    def subscriptions(self, seen: Seen) -> Sequence[Each[EveryMessage]]:
        return (Each(Started), Each(Poke), Each(Doubled))

    @override
    def view(self, seen: Seen) -> Seen:
        return seen


type TickMessage = Tick | Sample[Time, Tick]


@dataclass(frozen=True)
class DoublesTicks(Machine[int, TickMessage, int, Double]):
    """It holds each tick and the time at each tick. At a tick it causes its
    number to be doubled. A sample it supports only if it `samples`. Its view is
    how many messages it was given.
    """

    samples: bool

    @override
    def init(self) -> int:
        return 0

    @override
    def update(self, count: int, message: TickMessage) -> Next[int, Double]:
        match message:
            case Tick(n):
                return count + 1, (Double(n),)
            case Sample():
                assert self.samples, message
                return count + 1, ()

    @override
    def subscriptions(self, count: int) -> Sequence[Subscription[TickMessage]]:
        return (Each(Tick), Sampled(Time, at=Tick))

    @override
    def view(self, count: int) -> int:
        return count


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


@dataclass(frozen=True)
class Batch:
    """A frozen event that is not a value: its list can change after it is given."""

    items: list[int]


@dataclass
class Bell:
    """A host module: a bell, which rings only while its source runs."""

    runs: bool = False

    def hold(self, hold: Hold, _give: Give) -> None:
        self.runs = any(issubclass(Rang, source) for source in hold.sources)

    def ring(self, _ring: Ring, give: Give) -> None:
        if self.runs:
            give(Rang())


class DescribePump:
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

    def it_holds_and_shows_as_a_call_does_before_it_performs_what_it_caused(self):
        world, screen, bell = World[Seen](), Screen(), Bell()
        host = Host(
            Running(LooksAndRingsAtAPoke()),
            Performer(Look, screen.look) + Performer(Ring, bell.ring),
            world.performer
            + Performer[Show[Seen]](Show, screen.show)
            + Performer(Hold, bell.hold),
        )

        host.give(Poke())

        # The look sees what the poke's call shows; the ring, the bell it holds.
        assert world.shown[-1] == (Poke(), Looked((Poke(),)), Rang())

    def it_refuses_an_event_that_is_not_a_value_as_it_is_appended(self):
        batch, world = Batch([1, 2]), World[int]()
        host = Host(Running(Counter(by=1)), NOBODY, world.performer)

        with pytest.raises(AssertionError, match=re.escape(repr(batch))):
            host.give(Tick(1), batch)
        host.give(Tick(2))

        # Nothing of the refused give was appended.
        assert world.shown == [0, 1]

    def it_takes_nothing_once_a_drain_has_raised_and_says_so(self):
        world = World[int]()
        screen = Performer[Show[int]](Show, FlakyScreen().show)
        host = Host(Running(Counter(by=1)), NOBODY, world.performer + screen)

        with pytest.raises(RuntimeError, match="the screen failed once") as first:
            host.give(Tick(1))
        with pytest.raises(Failed) as later:
            host.give(Tick(2))

        assert later.value.__cause__ is first.value
        assert world.shown == [0, 1]

    def it_has_its_host_read_and_queue_nothing_once_it_has_failed(self):
        world, reads = World[int](), list[Read]()

        def read(read: Read) -> Sequence[Time]:
            reads.append(read)
            return ()

        screen = Performer[Show[int]](Show, FlakyScreen().show)
        reader = SyncPerformer(Read, read)
        host = Host(Running(Counter(by=1)), NOBODY, world.performer + screen + reader)
        with pytest.raises(RuntimeError, match="the screen failed once"):
            host.give(Tick(1))
        reads.clear()

        with pytest.raises(Failed):
            host.give(Tick(2), Tick(3))

        assert (reads, list(host.pump.queue)) == ([], [])

    @pytest.mark.parametrize(
        ("samples", "error", "messages", "performed"),
        [
            pytest.param(
                False,
                AssertionError,
                [Tick(1)],
                [],
                id="the program raised: nothing its event caused is performed",
            ),
            pytest.param(
                True,
                RuntimeError,
                [Tick(1), Sample(time(0), Tick(1))],
                [Double(1)],
                id="a performer raised: the program was given all of its event",
            ),
        ],
    )
    def it_fails_at_a_whole_event(
        self,
        samples: bool,
        error: type[Exception],
        messages: list[object],
        performed: list[object],
    ):
        doubled: list[object] = []

        def double(caused: Double, _give: Give) -> None:
            doubled.append(caused)
            raise RuntimeError("the doubler failed")

        records: list[Record] = []
        with monitoring("p", into=records.append):
            program = Monitor("p", DoublesTicks(samples))
            host = Host(
                Running(program), Performer(Double, double), World[int]().performer
            )
            with pytest.raises(error):
                host.give(Tick(1))

        assert [r.message for r in records if isinstance(r, Updated)] == messages
        assert doubled == performed

    @pytest.mark.parametrize(
        ("given", "messages"),
        [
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
                lambda: given(CausesThenHolds(), ((100, (Tick(1),)),)),
                [Tick(1), Sample(time(100), Tick(1)), Doubled(1, 2)],
                id="a result held from a later message of the event that caused it",
            ),
        ],
    )
    def it_gives_the_program_each_result_and_reading_at_its_turn(
        self, given: Callable[[], list[object]], messages: list[object]
    ):
        assert given() == messages

    def it_is_given_a_reading_just_before_every_event_the_start_an_event_a_result(
        self,
    ):
        taken: list[Record] = []
        with monitoring("run", into=taken.append):
            running = Monitor("run", Running(DoublesAtPoke()))
            _ = play(running, ((100, (Poke(),)),), DOUBLER)

        assert [r.message for r in taken if isinstance(r, Updated)] == [
            time(0),
            Started(),
            time(100),
            Poke(),
            time(100),
            Doubled(1, 2),
        ]
