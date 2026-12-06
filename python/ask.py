"""The asker, as `spec/ask/README.md` states it: it asks its host to double each
number it is given, and totals the doublings. Its state is the total.
"""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import override

from tea import tea


@dataclass(frozen=True)
class Asks(tea.Subscription[int]):
    """Numbers to double, each to be added to the total once doubled."""


@dataclass(frozen=True)
class Doubling:
    n: int
    double: int


@dataclass(frozen=True)
class Doublings(tea.Subscription[Doubling]):
    """Each doubling done, saying what was doubled."""


@dataclass(frozen=True)
class Hello(tea.Command):
    """A note sent once, at the start."""


@dataclass(frozen=True)
class Double(tea.Command):
    """Double `n`. The doubling is seen at `Doublings`."""

    n: int


@dataclass(frozen=True)
class Log(tea.Command):
    n: int


type Command = Hello | Double | Log
type Message = tea.Event[Asks, int] | tea.Event[Doublings, Doubling]


@dataclass(frozen=True)
class View:
    total: int


@dataclass(frozen=True)
class Asker(tea.Machine[int, Message, View, Command]):
    @override
    def init(self) -> tea.Next[int, Command]:
        return 0, (Hello(),)

    @override
    def update(self, total: int, msg: Message) -> tea.Next[int, Command]:
        match msg:
            case tea.Event(Asks(), n):
                return total, (Double(n), Log(n))
            case tea.Event(Doublings(), Doubling(_, double)):
                return total + double, ()

    @override
    def subscriptions(self, total: int) -> Sequence[Asks | Doublings]:
        return (Asks(), Doublings())

    @override
    def view(self, total: int) -> View:
        return View(total)


ASKER = tea.Monitor("asker", Asker())
