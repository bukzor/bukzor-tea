"""A host, generic: a pump, the world's events, and modules, each a performer.
And what every host gives, the program's start; and what it causes before
every event, a read of the dense sources.

Each arena's host gives its own events beside these (`browser.py`).
"""

from collections.abc import Callable, Iterable, Sequence
from dataclasses import dataclass
from typing import final

from .machine import Machine
from .pump import Pump

type Give = Callable[[object], None]
"""A module gives an event: the host gives it to the pump, behind what is queued."""


@dataclass(frozen=True)
class Started:
    """The program started. Its host gives it once, before any other event but
    the readings it gives just before it, as before every event.
    """


@dataclass(frozen=True)
class Read:
    """That each dense source be read: each sync performer of it returns the
    present reading of its sources, each an event of its source. The event they
    are read for waits on them. A host with no dense source has none.

    It is asked, not performed: a plain performer of it is never handed one.
    """


class Performer:
    """A host module: it performs each cause of the class `cause`, and gives
    what follows as events, whenever it follows.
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
class SyncPerformer(Performer):
    """A performer whose events follow at once: performing a cause, it returns
    them, so it has given them before it returns.
    """

    def __init__[Cause](
        self, cause: type[Cause], gives: Callable[[Cause], Sequence[object]]
    ):
        def giving(caused: object) -> Sequence[object]:
            assert isinstance(caused, cause), (cause, caused)
            return gives(caused)

        def performing(caused: Cause, give: Give) -> None:
            for event in gives(caused):
                give(event)

        super().__init__(cause, performing)
        self.gives: Callable[[object], Sequence[object]] = giving


@final
class Host[State, Message, View, Caused]:
    """A pump, and performers: of what the program causes; of what the pump
    causes, `Hold` and `Show`; and of `Read`, which it causes before every
    event, sync performers. It knows no program.

    It gives the pump `Started` first, and whatever the world and its
    performers give, all of it: the pump judges each at its turn.
    """

    def __init__(
        self,
        program: Machine[State, Message, View, Caused],
        performers: Iterable[Performer],
    ):
        self.performers: Sequence[Performer] = tuple(performers)
        self.performers_of_read: Sequence[SyncPerformer] = tuple(
            p
            for p in self.performers
            if isinstance(p, SyncPerformer) and issubclass(Read, p.cause)
        )
        self.pump: Pump[State, Message, View, Caused] = Pump(
            program, lambda caused: self.perform(caused, self.give)
        )
        self.give(Started())

    def perform(self, caused: object, give: Give) -> None:
        """Perform `caused` by each performer of a class it is of, in the order
        they were handed: at least one. Each gives what follows by `give`.
        """
        performers = [p for p in self.performers if isinstance(caused, p.cause)]
        assert performers, caused
        for performer in performers:
            performer.perform(caused, give)

    def give(self, *events: object) -> None:
        """Give the pump `events`, in order, each just after the readings each
        sync performer of `Read` returns, and have it drain. Every event but a
        reading passes here: the world's, each performer's, whenever it gives,
        and `Started`.
        """
        for event in events:
            for performer in self.performers_of_read:
                for reading in performer.gives(Read()):
                    self.pump.append(reading)
            self.pump.append(event)
        self.pump.drain()
