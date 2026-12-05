"""The asker, as `spec/ask/README.md` states it: it asks an interpreter to double
each number it is given, and totals the answers. Its state is the total.
"""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import override

from tea import host
from tea.machine import Machine, Next


@dataclass(frozen=True)
class Asks(host.Subscription[int]):
    """Numbers to double, each to be added to the total once doubled."""


@dataclass(frozen=True)
class Hello(host.Command[None]):
    """A note sent once, at the start."""


@dataclass(frozen=True)
class Double(host.Command[int]):
    n: int


@dataclass(frozen=True)
class Log(host.Command[None]):
    n: int


type Command = Hello | Double | Log
type Message = (
    host.Event[Asks, int]
    | host.Reply[Hello, None]
    | host.Reply[Double, int]
    | host.Reply[Log, None]
)


@dataclass(frozen=True)
class View:
    total: int


@dataclass(frozen=True)
class Asker(Machine[int, Message, None, View, Command]):
    @override
    def init(self, level: None) -> Next[int, Command]:
        return 0, (Hello(),)

    @override
    def update(self, total: int, msg: Message, level: None) -> Next[int, Command]:
        match msg:
            case host.Event(Asks(), n):
                return total, (Double(n), Log(n))
            case host.Reply(Double(), doubled):
                return total + doubled, ()
            case host.Reply(Hello() | Log(), _):
                return total, ()

    @override
    def subscriptions(self, total: int, level: None) -> Sequence[Asks]:
        return (Asks(),)

    @override
    def view(self, total: int, level: None) -> View:
        return View(total)


ASKER = Asker()
