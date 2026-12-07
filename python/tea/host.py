"""A host, generic: a pump, the world's events, and a performer, of modules.
And what every host gives, the program's start; and what it causes before
every event, a read of the dense sources.

Each arena's host gives its own events beside these (`browser.py`).
"""

from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import Never, Protocol, final

from .changes import Hold, Show
from .machine import Machine
from .par import Anywhere, Placed
from .pump import Pump

type Give = Callable[[object], None]
"""A module gives an event: the host gives it to the pump, behind what is queued."""

type Performing = Callable[[object, Give], None]
"""A module performs what is of its class, in any place, and nothing else."""

type Asking = Callable[[object], Sequence[object]]
"""A sync module returns what follows of what is of its class, and nothing of
anything else.
"""


@dataclass(frozen=True)
class Started:
    """The program started. Its host gives it once, before any other event but
    the readings it gives just before it, as before every event.
    """


@dataclass(frozen=True)
class Read:
    """That each dense source be read: each sync module of it returns the present
    reading of its sources, each an event of its source. The event they are read
    for waits on them. A host with no dense source has none.

    It is asked, not performed: a plain module of it is never handed one.
    """


class Performer[Cause]:
    """Host modules: of each cause of the class `Cause`, a performer. Each module
    performs what is of its class, and gives what follows as events, whenever it
    follows. Performing commutes with placing: a cause in a part's place
    (`par.py`) is performed as the cause it places, and what follows is given
    in the same place.

    `Performer(cause, perform)` is one module, of the class `cause`. `p + q` is
    the modules of both, in order: a performer of what either performs. `NOBODY`
    is no module, a performer of nothing. Of a generic class, name the type
    (`Performer[Show[int]](Show, show)`): pyright does not take it from
    `perform`.
    """

    def __init__(self, cause: type[Cause], perform: Callable[[Cause, Give], None]):
        def performing(caused: object, give: Give) -> None:
            if isinstance(caused, Placed):
                place = type(caused)
                performing(caused.value, lambda event: give(place(event)))
            elif isinstance(caused, cause):
                perform(caused, give)

        self.modules: Sequence[Performing] = (performing,)
        self.sync_modules: Sequence[Asking] = ()

    def __add__[Other](self, other: Performer[Other]) -> Performer[Cause | Other]:
        return _performer(
            (*self.modules, *other.modules), (*self.sync_modules, *other.sync_modules)
        )

    def perform(self, caused: Anywhere[Cause], give: Give) -> None:
        """Perform `caused` by each module of a class it is of, in order."""
        for performing in self.modules:
            performing(caused, give)

    def ask(self, caused: object) -> list[object]:
        """What each sync module of a class `caused` is of returns, in order."""
        return [event for asking in self.sync_modules for event in asking(caused)]


def _performer[Cause](
    modules: Sequence[Performing], sync_modules: Sequence[Asking]
) -> Performer[Cause]:
    """The performer of `modules`, of which `sync_modules` are sync: of `Cause`,
    which the caller vouches for.
    """
    kind: type[Performer[Cause]] = Performer
    performer = kind.__new__(kind)
    performer.modules, performer.sync_modules = modules, sync_modules
    return performer


NOBODY: Performer[Never] = _performer((), ())
"""No module: a performer of nothing."""


class Performs[Cause](Protocol):
    """What a host is handed: it performs each `Cause`, and it is asked of
    `Read`. A `Performer` is one, of its causes in any place.
    """

    def perform(self, caused: Cause, give: Give, /) -> None: ...

    def ask(self, caused: object, /) -> Sequence[object]: ...


@final
class SyncPerformer[Cause](Performer[Cause]):
    """A module whose events follow at once: performing a cause, it returns
    them, so it has given them before it returns.
    """

    def __init__(self, cause: type[Cause], gives: Callable[[Cause], Sequence[object]]):
        def performing(caused: Cause, give: Give) -> None:
            for event in gives(caused):
                give(event)

        def asking(caused: object) -> Sequence[object]:
            return gives(caused) if isinstance(caused, cause) else ()

        super().__init__(cause, performing)
        self.sync_modules = (asking,)


@final
class Host[State, Message, View, Caused]:
    """A pump, and a performer: of what the program causes, and of what the pump
    causes, `Hold` and `Show`. It asks its sync modules of `Read` before every
    event. It knows no program.

    The checker refuses a host whose performer does not perform each class its
    program causes, and `Hold` and `Show`.

    It gives the pump `Started` first, and whatever the world and its modules
    give, all of it: the pump judges each at its turn.
    """

    def __init__(
        self,
        program: Machine[State, Message, View, Caused],
        performer: Performs[Caused | Hold | Show[View]],
    ):
        self.performer = performer
        self.pump: Pump[State, Message, View, Caused] = Pump(program, self.perform)
        self.give(Started())

    def perform(self, caused: Caused | Hold | Show[View]) -> None:
        """Perform `caused` by each module of a class it is of, in order. Each
        gives what follows to the host.
        """
        self.performer.perform(caused, self.give)

    def give(self, *events: object) -> None:
        """Give the pump `events`, in order, each just after the readings its sync
        modules of `Read` return, and have it drain. Every event but a reading
        passes here: the world's, each module's, whenever it gives, and
        `Started`.
        """
        for event in events:
            for reading in self.performer.ask(Read()):
                self.pump.append(reading)
            self.pump.append(event)
        self.pump.drain()
