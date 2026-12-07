"""The asker, as `spec/ask/README.md` states it: it asks its host to double each
number it is given, and totals the doublings. Its state is the total.
"""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import override

from tea import tea


@dataclass(frozen=True)
class Ask:
    """Someone asks that `n` be doubled, and added to the total once doubled."""

    n: int


@dataclass(frozen=True)
class Doubled:
    """`n` was doubled, giving `doubled`."""

    n: int
    doubled: int


@dataclass(frozen=True)
class Hello:
    """A note, caused once, at the start."""


@dataclass(frozen=True)
class Double:
    """That `n` be doubled. Its result is a `Doubled`."""

    n: int


@dataclass(frozen=True)
class Log:
    """A note of `n`, caused at each ask."""

    n: int


type Message = tea.Started | Ask | Doubled
type Caused = Hello | Double | Log


@dataclass(frozen=True)
class View:
    total: int


@dataclass(frozen=True)
class Asker(tea.Machine[int, Message, View, Caused]):
    @override
    def init(self) -> int:
        return 0

    @override
    def update(self, total: int, message: Message) -> tea.Next[int, Caused]:
        match message:
            case tea.Started():
                return total, (Hello(),)
            case Ask(n):
                return total, (Double(n), Log(n))
            case Doubled(_, doubled):
                return total + doubled, ()

    @override
    def subscriptions(self, total: int) -> Sequence[tea.Each[Message]]:
        return (tea.Each(tea.Started), tea.Each(Ask), tea.Each(Doubled))

    @override
    def view(self, total: int) -> View:
        return View(total)


ASKER = tea.Monitor("asker", Asker())
