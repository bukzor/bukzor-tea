"""What a test is written with: a test's world, the arena its host runs in; a
program, or its run, played on the host through a script, and what the program
is given there; what monitors record of a program stepped by hand; and what a
subscription's mealy machine gives.
"""

from collections.abc import Iterable, Sequence
from dataclasses import dataclass, field

from ..core.changes import Hold, Show
from ..core.clock import Instant, Time
from ..core.fixtures import DOUBLER, Double
from ..core.loop import Output, step
from ..core.machine import Event, Give, Machine, Mealy, Source, Subscription
from ..core.run import Run, Running
from ..record.monitor import Monitor, Record, Updated, monitoring
from .hosting import NOBODY, Host, Performer, Performs, Read, SyncPerformer


@dataclass
class World[View]:
    """A test's world, the arena its host runs in: its clock, which reads `now`,
    its one dense source; and what its host handed it, each set of sources
    held and each view shown.
    """

    now: Instant = Instant(0)
    held: list[Sequence[Source]] = field(default_factory=list[Sequence[Source]])
    shown: list[View] = field(default_factory=list[View])

    def hold(self, hold: Hold, _give: Give) -> None:
        self.held.append(hold.sources)

    def show(self, show: Show[View], _give: Give) -> None:
        self.shown.append(show.view)

    def read(self, _read: Read) -> tuple[Time]:
        return (Time(self.now),)

    @property
    def performer(self) -> Performer[Hold | Show[View] | Read]:
        """The modules its host is handed: of `Hold` and `Show`, and a sync
        module of `Read`.
        """
        return (
            Performer(Hold, self.hold)
            + Performer[Show[View]](Show, self.show)
            + SyncPerformer(Read, self.read)
        )


type Script = Sequence[tuple[int, Sequence[Event]]]
"""Moments: the world's time, in ms, and the events that happen then, together."""


def run[State, Message, View, Caused](
    program: Machine[State, Message, View, Caused],
    script: Script,
    performer: Performs[Caused] = NOBODY,
) -> World[View]:
    """The world of a host with `performer` and the world's, having run
    `program` through `script`. The program may cause what `performer`
    performs, in any place.
    """
    return play(Running(program), script, performer)


def play[State, Message, View, Caused](
    running: Machine[
        Run[State, Message, View, Caused], object, View, Output[Message, View, Caused]
    ],
    script: Script,
    performer: Performs[Caused] = NOBODY,
) -> World[View]:
    """As `run`, of a program's run as a tea machine: `Running(program)`, or a
    monitor of it.
    """
    world = World[View]()
    host = Host(running, performer, world.performer)
    for at, events in script:
        world.now = Instant(at)
        host.give(*events)
    return world


def given[State, Message, View](
    program: Machine[State, Message, View, Double],
    script: Script,
) -> list[object]:
    """Each message `program` is given, in order, while it runs through
    `script` on a host with the doubler.
    """
    records: list[Record] = []
    with monitoring("given", into=records.append):
        _ = run(Monitor("given", program), script, DOUBLER)
    return [r.message for r in records if isinstance(r, Updated)]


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
