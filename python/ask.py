"""The asker, as `spec/ask/README.md` states it: it asks an interpreter to double
each number it is given, and totals the answers. Its state is the total.
"""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import override

from tea import tea
from tea.sources import sources


@dataclass(frozen=True)
class Asks(sources.Subscription[int]):
    """Numbers to double, each to be added to the total once doubled."""


@dataclass(frozen=True)
class Hello(sources.Command[None]):
    """A note sent once, at the start."""


@dataclass(frozen=True)
class Double(sources.Command[int]):
    n: int


@dataclass(frozen=True)
class Log(sources.Command[None]):
    n: int


type Command = Hello | Double | Log
type Message = (
    sources.Event[Asks, int]
    | sources.Reply[Hello, None]
    | sources.Reply[Double, int]
    | sources.Reply[Log, None]
)


@dataclass(frozen=True)
class View:
    total: int


@dataclass(frozen=True)
class Asker(tea.Machine[int, Message, None, View, Command]):
    @override
    def init(self, level: None) -> tea.Next[int, Command]:
        return 0, (Hello(),)

    @override
    def update(self, total: int, msg: Message, level: None) -> tea.Next[int, Command]:
        match msg:
            case sources.Event(Asks(), n):
                return total, (Double(n), Log(n))
            case sources.Reply(Double(), doubled):
                return total + doubled, ()
            case sources.Reply(Hello() | Log(), _):
                return total, ()

    @override
    def subscriptions(self, total: int, level: None) -> Sequence[Asks]:
        return (Asks(),)

    @override
    def view(self, total: int, level: None) -> View:
        return View(total)


ASKER = Asker()
