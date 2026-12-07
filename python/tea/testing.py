"""What a test is written with: a test's world, its clock and what its host is
handed; the doubler, a host module, and a performer recorded; a program run on
the host through a script, and what the program is given there, as written and
as its reference; what monitors record of a program stepped by hand; and what a
subscription's mealy machine gives.
"""

from collections.abc import Iterable, Sequence
from dataclasses import dataclass, field

from .clock import Instant
from .host import Give, Host, Performer
from .loop import step
from .machine import Machine, Mealy, Source, Subscription
from .monitor import Monitor, Record, Updated, monitoring
from .reference import Reference


@dataclass
class World[View]:
    """A test's world: its clock, which reads `now`; and what its host was
    handed, each sources held and each view drawn.
    """

    now: Instant = Instant(0)
    reconciled: list[Sequence[Source]] = field(default_factory=list[Sequence[Source]])
    drawn: list[View] = field(default_factory=list[View])

    def clock(self) -> Instant:
        return self.now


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
    `program` through `script`, its clock reading each moment's time.
    """
    world = World[View]()
    host = Host(
        program, performers, world.reconciled.append, world.drawn.append, world.clock
    )
    for at, events in script:
        world.now = Instant(at)
        host.happen(*events)
    return world


type Given = tuple[list[Updated], object]


def given[State, Message, View](
    program: Machine[State, Message, View, Double],
    script: Script,
) -> Given:
    """Each call of `update` of the machine monitored as "given", while `program`
    runs through `script`: each message it is given, and what that caused. And
    the view the host draws last.

    Not every view drawn: the reference gives several messages at one event, and
    the host draws only the last of them.
    """
    records: list[Record] = []
    with monitoring("given", into=records.append):
        world = run(program, script, DOUBLER)
    return [r for r in records if isinstance(r, Updated)], world.drawn[-1]


def as_written_and_reference[State, Message, View](
    program: Machine[State, Message, View, Double],
    script: Script,
) -> tuple[Given, Given]:
    """What `program` is given, run through `script` as it is written, and as
    its reference, each on a host with the doubler.
    """
    monitored = Monitor("given", program)
    return given(monitored, script), given(Reference(monitored), script)


def records[State, Message, View, Caused](
    program: Machine[State, Message, View, Caused],
    events: Iterable[object],
    *names: str,
) -> list[Record]:
    """What the monitors named `names` record while `program` begins, and is
    given `events`.
    """
    records: list[Record] = []
    with monitoring(*names, into=records.append):
        state = program.init()
        for event in events:
            state, _ = step(program, state, event)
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
