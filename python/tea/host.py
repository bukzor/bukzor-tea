"""A host, generic: a pump, the world's events, and modules. And what every host
gives: the program's start, and the world's time.

Each arena's host gives its own events beside these (`browser.py`).
"""

from collections.abc import Callable, Iterable, Sequence
from dataclasses import dataclass
from typing import NewType, final

from .machine import Machine, Source
from .pump import Pump

Instant = NewType("Instant", int)  # a point in time, in whole ms


@dataclass(frozen=True)
class Started:
    """The program started. Its host gives it once, before every other event but
    a dense source's readings.
    """


@dataclass(frozen=True)
class Time:
    """A reading of the world's clock, which is a dense source: one with a
    reading just before every other event's turn. Its host gives that one, and
    leaves out the rest.
    """

    now: Instant


type Give = Callable[[object], None]
"""A module gives an event: the pump is given it, behind what is queued."""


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
    """A pump, and the modules a program's host needs: a performer of each class
    of cause the program causes; a reconciler of each level-output, the sources
    the program holds and its view; and the world's clock. It knows no program.

    It gives the pump `Started` first, and whatever the world and its
    performers give, all of it: the pump judges each at its turn. Before each,
    it gives a reading of the clock, the same until the pump has drained.
    """

    def __init__(
        self,
        program: Machine[State, Message, View, Caused],
        performers: Iterable[Performer],
        reconcile_sources: Callable[[Sequence[Source]], None],
        reconcile_view: Callable[[View], None],
        clock: Callable[[], Instant],
    ):
        self.performers: dict[type[object], Performer] = {
            p.cause: p for p in performers
        }
        self.clock: Callable[[], Instant] = clock
        self.reading: Time = Time(clock())
        self.pump: Pump[State, Message, View, Caused] = Pump(
            program, self.perform, reconcile_sources, reconcile_view, self.read
        )
        self.happen(Started())

    def perform(self, caused: Caused) -> None:
        """Perform `caused` by the performer of its class."""
        self.performers[type(caused)].perform(caused, self.give)

    def read(self, source: Source) -> Time:
        """The clock's reading just before this turn."""
        assert source is Time, source
        return self.reading

    def give(self, event: object) -> None:
        self.pump.append(self.reading)
        self.pump.append(event)

    def happen(self, *events: object) -> None:
        """The world gives `events`, together, at the clock's reading; then the
        pump drains.
        """
        self.reading = Time(self.clock())
        for event in events:
            self.give(event)
        self.pump.drain()
