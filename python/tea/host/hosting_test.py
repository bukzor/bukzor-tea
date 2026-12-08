import re
import shutil
import subprocess
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import override

import pytest

from ..core.changes import Hold
from ..core.clock import Instant, Time
from ..core.fixtures import (
    Counter,
    Double,
    Doubled,
    Poke,
    Position,
    Tick,
    time,
)
from ..core.machine import Each, Give, Machine, Next, Placed, Subscription
from ..core.par import MachinePair
from ..core.run import Running
from ..core.sampling import Sample, Sampled
from ..core.started import Started
from .fixtures import DOUBLER, doubles
from .hosting import NOBODY, Host, Performer, Read, SyncPerformer
from .testing import World, run

REFUSED = Path(__file__).with_name("test_host_refused.py")
"""What the checker is expected to refuse."""


@dataclass(frozen=True)
class DoubleTwice(Double):
    """That `n` be doubled, asked twice."""


type Seen = tuple[object, ...]
type WhereAndWhen = Sample[Time, Poke] | Sample[Position, Poke]


@dataclass(frozen=True)
class WhereAndWhenPoked(Machine[Seen, WhereAndWhen, Seen]):
    """It holds the time and the pointer's position at each poke. Its view is
    every message it was given.
    """

    @override
    def init(self) -> Seen:
        return ()

    @override
    def update(self, seen: Seen, message: WhereAndWhen) -> Next[Seen]:
        return (*seen, message), ()

    @override
    def subscriptions(self, seen: Seen) -> Sequence[Subscription[WhereAndWhen]]:
        return (Sampled(Time, at=Poke), Sampled(Position, at=Poke))

    @override
    def view(self, seen: Seen) -> Seen:
        return seen


@dataclass(frozen=True)
class CausesAtTheStart[Cause](Machine[Seen, Started | Doubled, Seen, Cause]):
    """At the start it causes each of `causes`, and it holds each doubled. Its
    view is every doubled it was given.
    """

    causes: tuple[Cause, ...]

    @override
    def init(self) -> Seen:
        return ()

    @override
    def update(self, seen: Seen, message: Started | Doubled) -> Next[Seen, Cause]:
        match message:
            case Started():
                return seen, self.causes
            case Doubled():
                return (*seen, message), ()

    @override
    def subscriptions(self, seen: Seen) -> Sequence[Each[Started | Doubled]]:
        return (Each(Started), Each(Doubled))

    @override
    def view(self, seen: Seen) -> Seen:
        return seen


@dataclass(frozen=True)
class TimesAndTicks(Machine[Seen, Time | Tick, Seen]):
    """It holds each time and each tick. Its view is every one it was given."""

    @override
    def init(self) -> Seen:
        return ()

    @override
    def update(self, seen: Seen, message: Time | Tick) -> Next[Seen]:
        return (*seen, message), ()

    @override
    def subscriptions(self, seen: Seen) -> Sequence[Each[Time | Tick]]:
        return (Each(Time), Each(Tick))

    @override
    def view(self, seen: Seen) -> Seen:
        return seen


def ticks_once_started(_hold: Hold, give: Give) -> None:
    """A source that gives a tick as it is started."""
    give(Tick(1))


@dataclass
class Pointer:
    """A host module: a pointer, a dense source, unplugged once it has been read
    `reads` times.
    """

    reads: int

    def read(self, _read: Read) -> tuple[Position]:
        if self.reads == 0:
            raise RuntimeError("the pointer is unplugged")
        self.reads -= 1
        return (Position(0),)


class DoublesByHand:
    """A program's performer written by hand, of `perform` alone."""

    def perform(self, caused: Double, give: Give, /) -> None:
        doubles(caused, give)


class DescribePerformer:
    def it_places_what_a_module_gives_by_the_give_it_gives_through(self):
        gives: list[Give] = []

        def double_through_the_first_give(caused: Double, give: Give) -> None:
            gives.append(give)
            doubles(caused, gives[0])

        program = MachinePair(
            CausesAtTheStart((Double(5),)), CausesAtTheStart((Double(7),))
        )
        world = run(program, (), Performer(Double, double_through_the_first_give))

        # Each doubled is given in the first cause's place.
        assert world.shown[-1] == (
            Placed(0, (Doubled(5, 10), Doubled(7, 14))),
            Placed(1, ()),
        )

    def it_refuses_a_place_class_as_it_performs_in_any_place(self):
        with pytest.raises(AssertionError, match="Placed"):
            _ = Performer[Placed[int, Double]](Placed, lambda _caused, _give: None)

    def it_refuses_to_be_a_plain_performer_of_read_which_is_asked(self):
        with pytest.raises(AssertionError, match=re.escape("SyncPerformer(Read")):
            _ = Performer(Read, lambda _read, _give: None)


class DescribeHost:
    def it_performs_a_cause_by_each_performer_of_a_class_it_is_of(self):
        twice = Performer(DoubleTwice, doubles)
        program = CausesAtTheStart((DoubleTwice(3), Double(4)))

        world = run(program, (), DOUBLER + twice)

        assert world.shown[-1] == (Doubled(3, 6), Doubled(3, 6), Doubled(4, 8))

    def it_fails_naming_a_cause_no_module_performs(self):
        # The checker passes it: a `type[Double]` admits a class below it.
        twice_only = Performer[Double](DoubleTwice, doubles)

        with pytest.raises(AssertionError, match=re.escape("Double(n=4)")):
            _ = Host(
                Running(CausesAtTheStart((Double(4),))),
                twice_only,
                World[Seen]().performer,
            )

    def it_is_refused_by_the_checker_a_cause_nobody_performs(self, tmp_path: Path):
        refused = shutil.copy(REFUSED, tmp_path)
        checked = subprocess.run(
            ("basedpyright", refused),
            cwd=REFUSED.parents[2],
            capture_output=True,
            text=True,
            check=False,
        )

        lines = list(enumerate(REFUSED.read_text().splitlines(), start=1))
        calls = [n for n, line in lines if line.startswith("    _ = ")]
        refused = [n for n, _ in lines if f"{REFUSED.name}:{n}:" in checked.stdout]
        assert refused == calls, checked.stdout
        assert checked.stdout.count(" - error: ") == len(calls), checked.stdout

    def it_is_handed_a_program_performer_that_only_performs(self):
        world = World[Seen]()

        _ = Host(
            Running(CausesAtTheStart((Double(4),))), DoublesByHand(), world.performer
        )

        assert world.shown[-1] == (Doubled(4, 8),)

    def it_hands_the_world_only_what_the_pump_causes(self):
        world, mine = World[Seen](), list[object]()

        _ = Host(
            Running(CausesAtTheStart((Hold(()),))),
            Performer(Hold, lambda hold, _: mine.append(hold)),
            world.performer,
        )

        assert mine == [Hold(())]
        assert world.held == [(Started, Doubled)]

    def it_reads_each_dense_source_a_module_of_its_own(self):
        pointer = SyncPerformer(Read, lambda _: (Position(3),))
        world = World[Seen](now=Instant(100))
        host = Host(Running(WhereAndWhenPoked()), NOBODY, world.performer + pointer)

        host.give(Poke())

        assert world.shown[-1] == (
            Sample(time(100), Poke()),
            Sample(Position(3), Poke()),
        )

    def it_takes_what_a_source_gives_as_it_is_started(self):
        world = World[int]()

        _ = Host(
            Running(Counter(by=1)),
            NOBODY,
            world.performer + Performer(Hold, ticks_once_started),
        )

        assert world.shown == [0, 1]

    def it_takes_what_a_source_gives_after_the_drain_that_started_it(self):
        world = World[int]()
        started: list[Give] = []
        _ = Host(
            Running(Counter(by=1)),
            NOBODY,
            world.performer + Performer(Hold, lambda _, give: started.append(give)),
        )
        (give,) = started

        give(Tick(1))

        assert world.shown == [0, 1]

    def it_refuses_a_reading_in_a_place(self):
        placed = SyncPerformer(Read, lambda _: (Placed(0, Position(3)),))

        with pytest.raises(AssertionError, match=re.escape(repr(Position(3)))):
            _ = Host(Running(TimesAndTicks()), NOBODY, World[Seen]().performer + placed)

    def it_fails_and_queues_nothing_of_a_give_whose_reader_raises_outside_a_drain(
        self,
    ):
        world, pointer = World[Seen](), Pointer(reads=2)  # at the start and a tick
        host = Host(
            Running(TimesAndTicks()),
            NOBODY,
            world.performer + SyncPerformer(Read, pointer.read),
        )

        with pytest.raises(RuntimeError, match="the pointer is unplugged"):
            host.give(Tick(1), Tick(2))
        pointer.reads = 1
        world.now = Instant(5)
        host.give(Tick(3))

        # Nothing of the failed give was kept: not its first tick, nor a reading.
        assert world.shown[-1] == (time(0), time(5), Tick(3))
