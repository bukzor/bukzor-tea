"""A host, generic: a pump, the world's events, and two performers, of modules:
the program's, and the world's. And what it causes before every event, a read
of the dense sources.

Every host gives `Started` first (`tea/core/started.py`); each arena's host gives its
own events beside it (`tea/browser.py`).
"""

from collections.abc import Callable, Sequence
from dataclasses import dataclass
from itertools import chain
from typing import Never, Protocol, final

from ..core.core import (
    Anywhere,
    Event,
    Give,
    Hold,
    Machine,
    Output,
    Placed,
    Run,
    Show,
    Source,
    Started,
    Subscription,
    refuse_unless_class_of_events,
)
from .pump import Pump

type Performing = Callable[[object, Give], bool]
"""A module performs what is of its class, in any place, and nothing else: and
says whether it did.
"""

type Asking = Callable[[object], Sequence[Event]]
"""A sync module returns what follows of what is of its class, and nothing of
anything else.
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
    follows, through the `give` it was handed with that cause. Performing
    commutes with placing: a cause in a part's place (`tea/core/par.py`) is performed as
    the cause it places, and what a module gives through its `give` is given in
    the same place. A module that gives through a `give` handed with another
    cause gives in that cause's place; nothing checks that none does.

    `Performer(cause, perform)` is one module, of the class `cause`, which is
    not `Read`: that is asked, of a `SyncPerformer`, never performed. `p + q` is
    the modules of both, in order: a performer of what either performs. `NOBODY`
    is no module, a performer of nothing. Of a generic class, name the type
    (`Performer[Show[int]](Show, show)`): pyright does not take it from
    `perform`.
    """

    def __init__[Exact](
        self: Performer[Exact],
        cause: type[Exact],
        perform: Callable[[Exact, Give], None],
    ):
        """Its type is taken from `cause` and `perform` alone. Typed by the
        class's own parameter, one made inline would be widened to what its
        host expects, causes its module does not perform among them, as
        `type[...]` admits it.
        """
        refuse_unless_class_of_events(cause)
        assert isinstance(self, SyncPerformer) or Read not in cause.__mro__, (
            f"a plain performer of {cause!r} is never handed `Read()`, which is "
            "asked: a dense source is `SyncPerformer(Read, read)`, which returns "
            "its readings"
        )

        def performing(caused: object, give: Give) -> bool:
            if isinstance(caused, Placed):
                return performing(*caused.within(give))
            elif isinstance(caused, cause):
                perform(caused, give)
                return True
            else:
                return False

        self.modules: Sequence[Performing] = (performing,)
        self.sync_modules: Sequence[Asking] = ()

    def __add__[Other](self, other: Performer[Other]) -> Performer[Cause | Other]:
        return _performer(
            (*self.modules, *other.modules), (*self.sync_modules, *other.sync_modules)
        )

    def perform(self, caused: Anywhere[Cause], give: Give) -> None:
        """Perform `caused` by each module of a class it is of, in order. There
        is one, or it is an error that names `caused`, whatever the checker
        passed: a `type[Cause]` admits a class below `Cause`, whose module
        performs only some of it.
        """
        performed = [performing(caused, give) for performing in self.modules]
        assert any(performed), (
            f"no module performs {caused!r}: add one of its class, "
            f"`+ Performer({_unplaced(caused).__name__}, perform)`"
        )

    def ask(self, caused: object) -> list[Event]:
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


def _unplaced(caused: object) -> type[object]:
    """The class of what `caused` places, at any depth."""
    return _unplaced(caused.value) if isinstance(caused, Placed) else type(caused)


NOBODY: Performer[Never] = _performer((), ())
"""No module: a performer of nothing."""


class Performs[Cause](Protocol):
    """What performs each `Cause`: what a host is handed as the program's
    performer. A `Performer` is one, of its causes in any place.

    Asked of it: performing commutes with placing, as a `Performer`'s does of
    modules that each give through the `give` handed with their cause. Nothing
    checks that it does.
    """

    def perform(self, caused: Cause, give: Give, /) -> None: ...


class PerformsAndReads[Cause](Performs[Cause], Protocol):
    """What performs each `Cause`, and asked of `Read`, returns the readings:
    what a host is handed as the world's performer. A `Performer` is one. Its
    readings are in no place, as its host asserts: a reading in a place is
    never thinned, so a host could not leave it out.
    """

    def ask(self, read: Read, /) -> Sequence[Event]: ...


@final
class SyncPerformer[Cause](Performer[Cause]):
    """A module whose events follow at once: performing a cause, it returns
    them, so it has given them before it returns.
    """

    def __init__[Exact](
        self: SyncPerformer[Exact],
        cause: type[Exact],
        gives: Callable[[Exact], Sequence[Event]],
    ):
        """Its type is taken from its arguments alone, as a `Performer`'s."""

        def performing(caused: Exact, give: Give) -> None:
            for event in gives(caused):
                give(event)

        def asking(caused: object) -> Sequence[Event]:
            return gives(caused) if isinstance(caused, cause) else ()

        # Not `super()`, which is typed by the class's own parameter.
        base: type[Performer[Exact]] = Performer
        base.__init__(self, cause, performing)
        self.sync_modules = (asking,)


@final
class Host[State, Message, View, Caused]:
    """A pump of a program's run, `running` (`Running(program)`, or a monitor
    of it), and two performers: the program's, `performer`, of what the
    program causes; and the world's, `world`, of what the pump causes, `Hold`
    and `Show`. Each is handed only its own, so the world's never takes a
    program's cause for the pump's. It asks the world's sync modules of `Read`
    before every event, and leaves out every other event of a source it reads:
    so it refuses a subscription that could tell, as it is held. It knows no
    program.

    The checker refuses a host whose program's performer does not perform each
    class its program causes, or whose world's does not perform `Hold` and
    `Show`. So it refuses a program that causes `Hold` or `Show` but has no
    module of its own of it. Whatever it passes, a cause no module of a
    `Performer` performs is an error that names it, as it is caused. A module
    of both a cause and `Hold` is handed to both: of the cause, to the
    program's; of `Hold`, to the world's.

    Made, it gives the pump `Started` and has it drain: the world's modules are
    handed the first `Hold` and `Show`, and what the program causes at the start
    is performed, before it returns. Then it gives the pump whatever the world
    and its modules give, all of it: the pump judges each at its turn.
    """

    def __init__(
        self,
        running: Machine[
            Run[State, Message, View, Caused],
            object,
            View,
            Output[Message, View, Caused],
        ],
        performer: Performs[Caused],
        world: PerformsAndReads[Hold | Show[View]],
    ):
        self.performer, self.world = performer, world
        self.dense: set[Source] = set()
        self.pump: Pump[State, Message, View, Caused] = Pump(
            running, self.perform, self.change, self.refuse_unserved
        )
        self.give(Started())

    def perform(self, caused: Caused) -> None:
        """Perform what the program caused by each of the program's modules of a
        class it is of, in order. Each gives what follows to the host.
        """
        self.performer.perform(caused, self.give)

    def refuse_unserved(self, subscriptions: Sequence[Subscription[object]]) -> None:
        """Refuse each of `subscriptions` that names a dense source, one whose
        readings the host has read, and does not sample it: it could tell that
        the host leaves out every event of the source but those it reads, and
        what it gave would turn on events nobody holds. A host with no dense
        source refuses nothing.
        """
        for subscription in subscriptions:
            for dense in self.dense:
                names = any(issubclass(dense, s) for s in subscription.sources)
                samples = any(issubclass(dense, s) for s in subscription.samples)
                assert samples or not names, (
                    f"{subscription!r} is refused: it would be given every event "
                    f"of `{dense.__name__}`, a dense source, which this host "
                    "reads only just before each other event; sample it, "
                    f"`Sampled({dense.__name__}, at=...)`"
                )

    def change(self, change: Hold | Show[View]) -> None:
        """Perform what the pump caused by each of the world's modules of a class
        it is of, in order. Each gives what follows to the host.
        """
        self.world.perform(change, self.give)

    def give(self, *events: Event) -> None:
        """Give the pump `events`, in order, each just after the readings the
        world's sync modules of `Read` return, and have it drain: all of them,
        or none, if a reader raises or the pump refuses one. Once the pump has
        failed, it does nothing but raise `Failed`: it reads nothing. Every
        event but a reading passes here: the world's, each module's, whenever
        it gives, and `Started`. From one thread only: the pump's guard against
        a drain within a drain is not a lock.
        """
        self.pump.refuse_if_failed()
        with_readings = [(*self.read(), event) for event in events]
        self.pump.append(*chain.from_iterable(with_readings))
        self.pump.drain()

    def read(self) -> Sequence[Event]:
        """Ask the world's sync modules of `Read`: what they return, each a
        reading in no place, of a source that is then dense.
        """
        readings = self.world.ask(Read())
        assert not any(isinstance(r, Placed) for r in readings), (
            f"a reading in a place, among {readings!r}: a reader returns what it "
            "reads in no place, as a reading in a place is never thinned, so "
            "its host could not leave it out"
        )
        self.dense.update(type(reading) for reading in readings)
        return readings
