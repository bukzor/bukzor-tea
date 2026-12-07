"""A host, generic: a pump, the world's events, and modules, each a performer.
And what every host gives: the program's start.

Each arena's host gives its own events beside these (`browser.py`).
"""

from collections.abc import Callable, Iterable
from dataclasses import dataclass
from typing import final

from .machine import Machine
from .pump import Give, Pump


@dataclass(frozen=True)
class Started:
    """The program started. Its host gives it once, before every other event but
    what is given as the program's first subscriptions are held.
    """


@final
class Performer:
    """A host module: it performs each cause of the class `cause`, and gives
    what follows as events.
    """

    def __init__[Cause](
        self, cause: type[Cause], perform: Callable[[Cause, Give], None]
    ):
        def performing(caused: object, give: Give) -> None:
            assert isinstance(caused, cause), (cause, caused)
            perform(caused, give)

        self.cause: type[object] = cause
        self.perform: Callable[[object, Give], None] = performing


@final
class Host[State, Message, View, Caused]:
    """A pump, and a performer of each class of cause: of what the program
    causes, and of what the pump causes, `Hold` and `Show`. It knows no
    program.

    It gives the pump `Started` first, and whatever the world and its
    performers give, all of it: the pump judges each at its turn.
    """

    def __init__(
        self,
        program: Machine[State, Message, View, Caused],
        performers: Iterable[Performer],
    ):
        self.performers: dict[type[object], Performer] = {
            p.cause: p for p in performers
        }
        self.pump: Pump[State, Message, View, Caused] = Pump(program, self.perform)
        self.give(Started())

    def perform(self, caused: object, give: Give) -> None:
        """Perform `caused` by the performer of the first class it is of, in its
        class's method resolution order, that has one.
        """
        cause = next(c for c in type(caused).__mro__ if c in self.performers)
        self.performers[cause].perform(caused, give)

    def give(self, *events: object) -> None:
        """The world gives `events`, together; then the pump drains."""
        for event in events:
            self.pump.append(event)
        self.pump.drain()
