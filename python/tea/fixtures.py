"""Events, machines and a host module that several tests share."""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import override

from .clock import Instant, Time
from .host import Give, Performer
from .machine import Each, Machine, Next, Subscription
from .sampling import Sample, Sampled


@dataclass(frozen=True)
class Tick:
    """A numbered tick."""

    n: int


@dataclass(frozen=True)
class Tock(Tick):
    """A tick of another kind."""


@dataclass(frozen=True)
class Poke:
    """A poke, which carries nothing."""


def time(ms: int) -> Time:
    return Time(Instant(ms))


@dataclass(frozen=True)
class Position:
    """A reading of a pointer, a second dense source: where it is."""

    x: int


@dataclass(frozen=True)
class Counter(Machine[int, Tick, int]):
    """It counts ticks, `by` at a time. Its view is the count."""

    by: int

    @override
    def init(self) -> int:
        return 0

    @override
    def update(self, count: int, tick: Tick) -> Next[int]:
        return count + self.by, ()

    @override
    def subscriptions(self, count: int) -> Sequence[Each[Tick]]:
        return (Each(Tick),)

    @override
    def view(self, count: int) -> int:
        return count


type TimeAtTick = Sample[Time, Tick]
type WitnessMessage = TimeAtTick | Poke
type Witnessed = tuple[WitnessMessage, ...]


@dataclass(frozen=True)
class Witness(Machine[Witnessed, WitnessMessage, Witnessed]):
    """It sees the time at each tick, and each poke. Its view is every message
    it was given, in order.
    """

    @override
    def init(self) -> Witnessed:
        return ()

    @override
    def update(self, seen: Witnessed, message: WitnessMessage) -> Next[Witnessed]:
        return (*seen, message), ()

    @override
    def subscriptions(self, seen: Witnessed) -> Sequence[Subscription[WitnessMessage]]:
        return (Sampled(Time, at=Tick), Each(Poke))

    @override
    def view(self, seen: Witnessed) -> Witnessed:
        return seen


@dataclass(frozen=True)
class Twice(Witness):
    """A witness that holds each of its subscriptions twice, and the time at each
    tock as well: a tock is a tick.
    """

    @override
    def subscriptions(self, seen: Witnessed) -> Sequence[Subscription[WitnessMessage]]:
        holds = super().subscriptions(seen)
        return (*holds, *holds, Sampled[Time, Tick](Time, at=Tock))


@dataclass(frozen=True)
class Double:
    """That `n` be doubled. Its result is a `Doubled`."""

    n: int


@dataclass(frozen=True)
class Doubled:
    """`n` was doubled, giving `doubled`."""

    n: int
    doubled: int


def doubles(caused: Double, give: Give) -> None:
    give(Doubled(caused.n, 2 * caused.n))


DOUBLER = Performer(Double, doubles)
"""The host module that doubles."""
