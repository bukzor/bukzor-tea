"""What a test is written with: a test host; a program run on it through a
script, and what the program is given there, as written and as its reference;
what monitors record of a program stepped by hand; and what a subscription's
mealy machine gives.
"""

from collections.abc import Callable, Iterable, Sequence
from dataclasses import dataclass
from typing import Protocol

from .host import Instant, Read, Started, Time
from .loop import step
from .machine import Machine, Mealy, Source, Subscription
from .monitor import Monitor, Record, monitoring
from .pump import Pump
from .reference import Reference

type Give = Callable[[object], None]
"""A source gives an event: the pump is given it, if the program holds its class."""


class Host[State, Message, View, Caused]:
    """A test host, made of modules, and knowing no program. Its sources run only
    while the program holds their classes, as a page's keyboard listener would.
    A module is caused to do something, and gives what follows as events of its
    own classes. It begins by giving `Started`, as a source gives any event.

    Its clock, the world's, is a dense source: it gives its reading just before
    each event any source gives, whether or not the program holds either, and
    at once when it is read. It moves only between drains.
    """

    def __init__(
        self,
        program: Machine[State, Message, View, Caused],
        perform: Callable[[Caused, Give], None],
    ):
        self.now: Instant = Instant(0)
        self.perform: Callable[[Caused, Give], None] = perform
        self.running: Sequence[Source] = ()
        self.reconciled: list[Sequence[Source]] = []
        self.drawn: list[View] = []
        self.pump: Pump[State, Message, View, Caused] = Pump(
            program,
            interpret=self.interpret,
            reconcile_sources=self.reconcile,
            reconcile_view=self.drawn.append,
        )
        self.happen(Started())

    def interpret(self, caused: Caused | Read) -> None:
        match caused:
            case Read(source):
                assert source is Time, source
                self.pump.append(Time(self.now))
            case _:
                self.perform(caused, self.give)

    def reconcile(self, sources: Sequence[Source]) -> None:
        self.running = sources
        self.reconciled.append(sources)

    def give(self, event: object) -> None:
        self.pump.append(Time(self.now))
        if isinstance(event, tuple(self.running)):
            self.pump.append(event)

    def happen(self, *events: object) -> None:
        """The world: sources give `events`, together, and the host drains the
        pump.
        """
        for event in events:
            self.give(event)
        self.pump.drain()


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
    """The host module that doubles."""
    give(Doubled(caused.n, 2 * caused.n))


class HostClass(Protocol):
    """A class of test host."""

    def __call__[State, Message, View, Caused](
        self,
        program: Machine[State, Message, View, Caused],
        perform: Callable[[Caused, Give], None],
    ) -> Host[State, Message, View, Caused]: ...


type Script = Sequence[tuple[int, Sequence[object]]]
"""Moments: the world's time, in ms, and the events that happen then, together."""


def run[State, Message, View, Caused](
    program: Machine[State, Message, View, Caused],
    script: Script,
    perform: Callable[[Caused, Give], None],
    host_class: HostClass = Host,
) -> Host[State, Message, View, Caused]:
    """A host whose modules are `perform`, having run `program` through
    `script`, its clock reading each moment's time.
    """
    host = host_class(program, perform)
    for at, events in script:
        host.now = Instant(at)
        host.happen(*events)
    return host


type Given = tuple[list[Record], object]


def given[State, Message, View](
    program: Machine[State, Message, View, Double],
    script: Script,
    host_class: HostClass = Host,
) -> Given:
    """Each call of `update` of the machine monitored as "given", while `program`
    runs through `script`: the state it is given each message in, and what
    follows. And the view the host draws last.

    Not every view drawn: the reference gives several messages at one event, and
    the host draws only the last of them.
    """
    records: list[Record] = []
    with monitoring("given", into=records.append):
        host = run(program, script, doubles, host_class)
    return [r for r in records if r.function == "update"], host.drawn[-1]


def as_written_and_reference[State, Message, View](
    program: Machine[State, Message, View, Double],
    script: Script,
    host_class: HostClass = Host,
) -> tuple[Given, Given]:
    """What `program` is given, run through `script` as it is written, and as
    its reference, each on a host of `host_class`.
    """
    monitored = Monitor("given", program)
    return (
        given(monitored, script, host_class),
        given(Reference(monitored), script, host_class),
    )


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
