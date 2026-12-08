"""Events and machines that several tests share."""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Literal, override

from .clock import Instant, Time
from .machine import Each, Machine, Next, Subscription
from .sampling import Sample, Sampled
from .started import Started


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


type HeldAgainMessage = Sample[Tick, Poke] | Position
type HeldAgainSeen = tuple[HeldAgainMessage, ...]


@dataclass(frozen=True)
class HeldAgain(Machine[HeldAgainSeen, HeldAgainMessage, HeldAgainSeen]):
    """It holds each position; and the latest tick at each poke while it has
    been given an even number of positions, so that one position drops it and
    the next takes it up again. Its view is every message it was given.
    """

    @override
    def init(self) -> HeldAgainSeen:
        return ()

    @override
    def update(
        self, seen: HeldAgainSeen, message: HeldAgainMessage
    ) -> Next[HeldAgainSeen]:
        return (*seen, message), ()

    @override
    def subscriptions(
        self, seen: HeldAgainSeen
    ) -> Sequence[Subscription[HeldAgainMessage]]:
        positions = sum(isinstance(m, Position) for m in seen)
        sampled = () if positions % 2 else (Sampled(Tick, at=Poke),)
        return (Each(Position), *sampled)

    @override
    def view(self, seen: HeldAgainSeen) -> HeldAgainSeen:
        return seen


type HeldAgainWithinMessage = Sample[Tick, Poke] | Sample[Tick, Position] | Position
type HeldAgainWithinSeen = tuple[HeldAgainWithinMessage, ...]


@dataclass(frozen=True)
class HeldAgainWithinAnEvent(
    Machine[HeldAgainWithinSeen, HeldAgainWithinMessage, HeldAgainWithinSeen]
):
    """It holds each position, and the latest tick at each position; and the
    latest tick at each poke, but not just after a position. So at a position,
    once it has seen a tick, the position drops the latest tick at each poke,
    and the tick at that position takes it up again, within one event. Its view
    is every message it was given.
    """

    @override
    def init(self) -> HeldAgainWithinSeen:
        return ()

    @override
    def update(
        self, seen: HeldAgainWithinSeen, message: HeldAgainWithinMessage
    ) -> Next[HeldAgainWithinSeen]:
        return (*seen, message), ()

    @override
    def subscriptions(
        self, seen: HeldAgainWithinSeen
    ) -> Sequence[Subscription[HeldAgainWithinMessage]]:
        at_positions = (Each(Position), Sampled(Tick, at=Position))
        if seen and isinstance(seen[-1], Position):
            return at_positions
        else:
            return (*at_positions, Sampled(Tick, at=Poke))

    @override
    def view(self, seen: HeldAgainWithinSeen) -> HeldAgainWithinSeen:
        return seen


@dataclass(frozen=True)
class Double:
    """That `n` be doubled. Its result is a `Doubled`."""

    n: int


@dataclass(frozen=True)
class Doubled:
    """`n` was doubled, giving `doubled`."""

    n: int
    doubled: int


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
