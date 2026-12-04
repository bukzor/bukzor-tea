"""The asker, as `spec/ask/README.md` states it: it asks an interpreter to double
each number it is given, and totals the answers. Its state is the total.
"""

from collections.abc import Sequence
from dataclasses import dataclass

from tea import Cmd, Inbox, Program, Subscription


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
class Hello:
    """A note sent once, at the start."""


@dataclass(frozen=True)
class Double:
    n: int


@dataclass(frozen=True)
class Log:
    n: int


type Request = Hello | Double | Log


@dataclass(frozen=True)
class View:
    total: int


@dataclass(frozen=True)
class Asker(Program[int, Message, None, View, Request]):
    def init(self, level: None) -> tuple[int, Sequence[Cmd[Request, Message]]]:
        return 0, (Cmd(Hello()),)

    def update(
        self, total: int, msg: Message, level: None
    ) -> tuple[int, Sequence[Cmd[Request, Message]]]:
        match msg:
            case Ask(n):
                return total, (Cmd(Double(n), reply=Answer), Cmd(Log(n)))
            case Answer(doubled):
                return total + doubled, ()

    def subscriptions(self, total: int, level: None) -> Sequence[Subscription[Message]]:
        return (Inbox(Ask),)

    def view(self, total: int, level: None) -> View:
        return View(total)


ASKER = Asker()
