from collections.abc import Sequence
from dataclasses import dataclass
from typing import override

from tea import tea


@dataclass(frozen=True)
class Tick:
    """A numbered tick."""

    n: int


@dataclass(frozen=True)
class Poke:
    """A poke, which carries nothing."""


@dataclass(frozen=True)
class Counter(tea.Machine[int, Tick, int]):
    """It counts ticks, `by` at a time. Its view is the count."""

    by: int

    @override
    def init(self) -> tea.Next[int]:
        return 0, ()

    @override
    def update(self, count: int, tick: Tick) -> tea.Next[int]:
        return count + self.by, ()

    @override
    def subscriptions(self, count: int) -> Sequence[tea.Each[Tick]]:
        return (tea.Each(Tick),)

    @override
    def view(self, count: int) -> int:
        return count
