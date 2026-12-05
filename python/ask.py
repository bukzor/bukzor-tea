"""The asker, as `spec/ask/README.md` states it: it asks an interpreter to double
each number it is given, and totals the answers. Its state is the total.
"""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import override

from tea import tea
from tea.sources import sources


@dataclass(frozen=True)
class Ask:
    """Double `n`, and add the answer to the total."""

    n: int


@dataclass(frozen=True)
class Answer:
    """A doubling's outcome."""

    doubled: int


type Message = Ask | Answer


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


@dataclass(frozen=True)
class View:
    total: int


@dataclass(frozen=True)
class Asker(tea.Machine[int, Message, None, View, tea.Request[Command, Message]]):
    @override
    def init(self, level: None) -> tea.Next[int, tea.Request[Command, Message]]:
        return 0, (tea.Request(Hello()),)

    @override
    def update(
        self, total: int, msg: Message, level: None
    ) -> tea.Next[int, tea.Request[Command, Message]]:
        match msg:
            case Ask(n):
                return total, (
                    tea.Request(Double(n), response_as=Answer),
                    tea.Request(Log(n)),
                )
            case Answer(doubled):
                return total + doubled, ()

    @override
    def subscriptions(
        self, total: int, level: None
    ) -> Sequence[sources.Subscription[Message]]:
        return (sources.Inbox(Ask),)

    @override
    def view(self, total: int, level: None) -> View:
        return View(total)


ASKER = Asker()
