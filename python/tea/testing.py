"""What a test is written with: a test's world, the arena its host runs in; the
doubler, a host module, and a performer recorded; a program run on the host
through a script, and what the program is given there; what monitors record of
a program stepped by hand; and what a subscription's mealy machine gives.
"""

from collections.abc import Iterable, Sequence
from dataclasses import dataclass, field

from .clock import Instant, Time
from .host import Host, Performer
from .loop import step
from .machine import Machine, Mealy, Subscription, sources_of
from .monitor import Monitor, Record, Updated, monitoring
from .pump import Give, Hold, Show
from .sampling import Sampled


@dataclass
class World[View]:
    """A test's world, the arena its host runs in: its clock, which reads `now`;
    and what its host handed it, each set of subscriptions held and each view
    shown.

    It does what the subscriptions held say. Its clock, a dense source, gives a
    reading as it starts, and one just before each event a held `Sampled` of it
    is taken at.
    """

    now: Instant = Instant(0)
    held: list[Sequence[Subscription[object]]] = field(
        default_factory=list[Sequence[Subscription[object]]]
    )
    shown: list[View] = field(default_factory=list[View])

    def hold(self, hold: Hold, give: Give) -> None:
        """Hold `hold.subscriptions`. If they newly name the clock, it starts,
        and gives its reading.
        """
        running = sources_of(self.held[-1]) if self.held else ()
        self.held.append(hold.subscriptions)
        if Time in sources_of(hold.subscriptions) and Time not in running:
            give(Time(self.now))

    def show(self, show: Show[View], _give: Give) -> None:
        self.shown.append(show.view)

    def happening(self, event: object) -> Sequence[object]:
        """`event`, just after a reading of the clock if a held `Sampled` of the
        clock is taken at it.
        """
        held = self.held[-1]
        taken = any(Sampled(Time, at=c) in held for c in type(event).__mro__)
        return (Time(self.now), event) if taken else (event,)


@dataclass(frozen=True)
class Double:
    """That `n` be doubled. Its result is a `Doubled`."""

    n: int


@dataclass(frozen=True)
class Doubled:
    """`n` was doubled, giving `doubled`."""

    n: int
    doubled: int


def doubles(caused: Double, give: Give) -> None:
    give(Doubled(caused.n, 2 * caused.n))


DOUBLER = Performer(Double, doubles)
"""The host module that doubles."""


def recorded(performer: Performer, into: list[object]) -> Performer:
    """`performer`, appending `into` each cause before it performs it."""

    def perform(caused: object, give: Give) -> None:
        into.append(caused)
        performer.perform(caused, give)

    return Performer(performer.cause, perform)


type Script = Sequence[tuple[int, Sequence[object]]]
"""Moments: the world's time, in ms, and the events that happen then, together."""


def run[State, Message, View, Caused](
    program: Machine[State, Message, View, Caused],
    script: Script,
    *performers: Performer,
) -> World[View]:
    """The world of a host whose performers are `performers`, having run
    `program` through `script`.
    """
    world = World[View]()
    arena = (Performer(Hold, world.hold), Performer(Show, world.show))
    host = Host(program, (*performers, *arena))
    for at, events in script:
        world.now = Instant(at)
        host.happen(*(e for event in events for e in world.happening(event)))
    return world


type Given = tuple[list[Updated], object]


def given[State, Message, View](
    program: Machine[State, Message, View, Double],
    script: Script,
) -> Given:
    """Each call of `update` of `program`, while it runs through `script` on a
    host with the doubler: each message it is given, and what that caused. And
    the view the host shows last.
    """
    records: list[Record] = []
    with monitoring("given", into=records.append):
        world = run(Monitor("given", program), script, DOUBLER)
    return [r for r in records if isinstance(r, Updated)], world.shown[-1]


def records[State, Message, View, Caused](
    program: Machine[State, Message, View, Caused],
    messages: Iterable[Message],
    *names: str,
) -> list[Record]:
    """What the monitors named `names` record while `program` begins, and is
    given `messages`.
    """
    records: list[Record] = []
    with monitoring(*names, into=records.append):
        state = program.init()
        for message in messages:
            state, _ = step(program, state, message)
    return records


def gives[Message](
    subscription: Subscription[Message], events: Iterable[object]
) -> list[Message]:
    """What the mealy machine of `subscription` gives at `events`, from its first
    state.
    """
    machine: Mealy[Message] = subscription
    given: list[Message] = []
    for event in events:
        machine, more = machine.step(event)
        given += more
    return given
