from collections.abc import Sequence
from dataclasses import dataclass
from typing import override

from .machine import Each, Machine, Next


@dataclass(frozen=True)
class Tick:
    """A numbered tick."""

    n: int


@dataclass(frozen=True)
class Poke:
    """A poke, which carries nothing."""


@dataclass(frozen=True)
class Counter(Machine[int, Tick, int]):
    """It counts ticks, `by` at a time. Its view is the count."""

    by: int

    @override
    def init(self) -> Next[int]:
        return 0, ()

    @override
    def update(self, count: int, tick: Tick) -> Next[int]:
        return count + self.by, ()

    @override
    def subscriptions(self, count: int) -> Sequence[Each[Tick]]:
        return (Each(Tick),)

    @override
    def view(self, count: int) -> int:
        return count
