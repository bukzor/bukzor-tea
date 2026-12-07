import re
import shutil
import subprocess
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import override

import pytest

from .changes import Hold, Show
from .clock import Instant, Time
from .fixtures import (
    DOUBLER,
    Counter,
    Double,
    Doubled,
    Poke,
    Position,
    Tick,
    doubles,
    time,
)
from .host import Give, Host, Performer, Read, Started, SyncPerformer
from .machine import Each, Machine, Next, Subscription
from .sampling import Sample, Sampled
from .testing import World, run

REFUSED = Path(__file__).with_name("host_refused.py")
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
class CausesAtTheStart(Machine[Seen, Started | Doubled, Seen, Double]):
    """At the start it causes each of `causes`, and it holds each doubled. Its
    view is every doubled it was given.
    """

    causes: tuple[Double, ...]

    @override
    def init(self) -> Seen:
        return ()

    @override
    def update(self, seen: Seen, message: Started | Doubled) -> Next[Seen, Double]:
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
    """A host module: a pointer, a dense source, which may be unplugged."""

    unplugged: bool = False

    def read(self, _read: Read) -> tuple[Position]:
        if self.unplugged:
            raise RuntimeError("the pointer is unplugged")
        return (Position(0),)


class DescribeHost:
    def it_performs_a_cause_by_each_performer_of_a_class_it_is_of(self):
        twice = Performer(DoubleTwice, doubles)
        program = CausesAtTheStart((DoubleTwice(3), Double(4)))

        world = run(program, (), DOUBLER + twice)

        assert world.shown[-1] == (Doubled(3, 6), Doubled(3, 6), Doubled(4, 8))

    def it_is_refused_by_the_checker_a_cause_nobody_performs(self, tmp_path: Path):
        refused = shutil.copy(REFUSED, tmp_path)
        checked = subprocess.run(
            ("basedpyright", refused),
            cwd=REFUSED.parent.parent,
            capture_output=True,
            text=True,
            check=False,
        )

        assert checked.stdout.count(" - error: ") == 2, checked.stdout
        assert checked.stdout.count('Type "Double" is not assignable') == 2, (
            checked.stdout
        )

    def it_fails_naming_a_cause_no_module_performs(self):
        """A host with no performer of `Show`, which pyright lets pass: when
        pyright refuses it, this test fails the checks, and the assertion goes.
        """

        def holds(_hold: Hold, _give: Give) -> None: ...

        with pytest.raises(AssertionError, match=re.escape(repr(Show(())))):
            _ = Host(CausesAtTheStart(()), DOUBLER + Performer(Hold, holds))

    def it_reads_each_dense_source_a_module_of_its_own(self):
        pointer = SyncPerformer(Read, lambda _: (Position(3),))

        world = run(WhereAndWhenPoked(), ((100, (Poke(),)),), pointer)

        assert world.shown[-1] == (
            Sample(time(100), Poke()),
            Sample(Position(3), Poke()),
        )

    def it_takes_what_a_source_gives_as_it_is_started(self):
        world = World[int]()

        _ = Host(Counter(by=1), world.performer + Performer(Hold, ticks_once_started))

        assert world.shown == [0, 1]

    def it_takes_what_a_source_gives_after_the_drain_that_started_it(self):
        world = World[int]()
        started: list[Give] = []
        _ = Host(
            Counter(by=1),
            world.performer + Performer(Hold, lambda _, give: started.append(give)),
        )
        (give,) = started

        give(Tick(1))

        assert world.shown == [0, 1]

    def it_fails_and_queues_nothing_when_a_reader_raises_outside_any_drain(self):
        world, pointer = World[Seen](), Pointer()
        host = Host(
            TimesAndTicks(), world.performer + SyncPerformer(Read, pointer.read)
        )

        pointer.unplugged = True
        with pytest.raises(RuntimeError, match="the pointer is unplugged"):
            host.give(Tick(1))
        pointer.unplugged = False
        world.now = Instant(5)
        host.give(Tick(2))

        # The clock's reading at the failed give was not kept.
        assert world.shown[-1] == (time(0), time(5), Tick(2))
