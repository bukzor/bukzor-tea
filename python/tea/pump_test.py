from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import Literal, Protocol, final, override

import pytest

from .host import Instant, Read, Started, Time
from .machine import Each, Machine, Next, Source, Subscription
from .machine_test import Poke, Tick
from .monitor import Monitor, Record, monitoring
from .pump import Pump
from .reference import Reference
from .reference_test import Tock, Twice, UntilPoked, Witness
from .sampling import Sample, Sampled
from .sampling_test import time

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


@dataclass(frozen=True)
class Switch(Machine[bool, Poke | Tick, bool]):
    """Each poke turns it on or off. It holds ticks only while it is on, and they
    change nothing. Its view is whether it is on.
    """

    @override
    def init(self) -> bool:
        return False

    @override
    def update(self, on: bool, message: Poke | Tick) -> Next[bool]:
        return (not on if isinstance(message, Poke) else on), ()

    @override
    def subscriptions(self, on: bool) -> Sequence[Each[Poke | Tick]]:
        return (Each(Poke), Each(Tick)) if on else (Each(Poke),)

    @override
    def view(self, on: bool) -> bool:
        return on


type Doubling = Literal["unstarted", "started"] | int
"""Not yet started; started, and waiting; or the first doubled."""


@dataclass(frozen=True)
class FirstDoubled(Machine[Doubling, Started | Doubled, int | None, Double]):
    """At the start it causes each of `ns` to be doubled, and keeps the first
    doubled. It holds the start until then, and `Doubled` from then until it
    has one. Its view is the first doubled, once it has one.
    """

    ns: tuple[int, ...]

    @override
    def init(self) -> Doubling:
        return "unstarted"

    @override
    def update(
        self, state: Doubling, message: Started | Doubled
    ) -> Next[Doubling, Double]:
        match message:
            case Started():
                return "started", tuple(Double(n) for n in self.ns)
            case Doubled(_, doubled):
                return doubled, ()

    @override
    def subscriptions(self, state: Doubling) -> Sequence[Each[Started | Doubled]]:
        match state:
            case "unstarted":
                return (Each(Started),)
            case "started":
                return (Each(Doubled),)
            case _:
                return ()

    @override
    def view(self, state: Doubling) -> int | None:
        return None if isinstance(state, str) else state


type PokedMessage = Sample[Time, Tick] | Sample[Time, Poke] | Poke
type PokedSeen = tuple[PokedMessage, ...]


@dataclass(frozen=True)
class TimesPokesOnceTicked(Machine[PokedSeen, PokedMessage, PokedSeen]):
    """It holds each poke, and the time at each tick; from its first message to
    its second poke, the time at each poke too. Its view is every message it
    was given.
    """

    @override
    def init(self) -> PokedSeen:
        return ()

    @override
    def update(self, seen: PokedSeen, message: PokedMessage) -> Next[PokedSeen]:
        return (*seen, message), ()

    @override
    def subscriptions(self, seen: PokedSeen) -> Sequence[Subscription[PokedMessage]]:
        holds = (Sampled(Time, at=Tick), Each(Poke))
        if seen and seen.count(Poke()) < 2:
            return (*holds, Sampled(Time, at=Poke))
        else:
            return holds

    @override
    def view(self, seen: PokedSeen) -> PokedSeen:
        return seen


type DoublingMessage = Sample[Time, Tick] | Poke | Doubled
type DoublingSeen = tuple[DoublingMessage, ...]


@dataclass(frozen=True)
class DoublesAtTick(Machine[DoublingSeen, DoublingMessage, DoublingSeen, Double]):
    """At the time at each tick it causes the tick's number to be doubled; once
    poked, it holds each doubled. Its view is every message it was given.
    """

    @override
    def init(self) -> DoublingSeen:
        return ()

    @override
    def update(
        self, seen: DoublingSeen, message: DoublingMessage
    ) -> Next[DoublingSeen, Double]:
        match message:
            case Sample(_, Tick(n)):
                return (*seen, message), (Double(n),)
            case _:
                return (*seen, message), ()

    @override
    def subscriptions(
        self, seen: DoublingSeen
    ) -> Sequence[Subscription[DoublingMessage]]:
        holds = (Sampled(Time, at=Tick), Each(Poke))
        return (*holds, Each(Doubled)) if Poke() in seen else holds

    @override
    def view(self, seen: DoublingSeen) -> DoublingSeen:
        return seen


type Seen = tuple[object, ...]


@dataclass(frozen=True)
class TimeAtEveryEvent(Machine[Seen, Sample[Time, object], Seen]):
    """It holds the time at every event. Its view is every message it was given."""

    @override
    def init(self) -> Seen:
        return ()

    @override
    def update(self, seen: Seen, message: Sample[Time, object]) -> Next[Seen]:
        return (*seen, message), ()

    @override
    def subscriptions(self, seen: Seen) -> Sequence[Sampled[Time, object]]:
        return (Sampled(Time, at=object),)

    @override
    def view(self, seen: Seen) -> Seen:
        return seen


type ReadingMessage = Time | Poke | Sample[Time, Tick]


@dataclass(frozen=True)
class TimeAtTickFromAReading(Machine[Seen, ReadingMessage, Seen]):
    """It holds each reading of the time and each poke; and the time at each
    tick while the last message it was given is a reading. Its view is every
    message it was given.
    """

    @override
    def init(self) -> Seen:
        return ()

    @override
    def update(self, seen: Seen, message: ReadingMessage) -> Next[Seen]:
        return (*seen, message), ()

    @override
    def subscriptions(self, seen: Seen) -> Sequence[Subscription[ReadingMessage]]:
        holds = (Each(Time), Each(Poke))
        if seen and isinstance(seen[-1], Time):
            return (*holds, Sampled(Time, at=Tick))
        else:
            return holds

    @override
    def view(self, seen: Seen) -> Seen:
        return seen


@final
class NoReadingBefore[State, Message, View, Caused](Host[State, Message, View, Caused]):
    """A test host whose clock gives no reading before an event."""

    @override
    def give(self, event: object) -> None:
        if isinstance(event, tuple(self.running)):
            self.pump.append(event)


@final
class ClockMovesAtRead[State, Message, View, Caused](
    Host[State, Message, View, Caused]
):
    """A test host whose clock moves on a millisecond each time it is read."""

    @override
    def interpret(self, caused: Caused | Read) -> None:
        if isinstance(caused, Read):
            self.now = Instant(self.now + 1)
        super().interpret(caused)


class HostClass(Protocol):
    """A class of test host, whose modules double."""

    def __call__[State, Message, View](
        self,
        program: Machine[State, Message, View, Double],
        perform: Callable[[Double, Give], None],
    ) -> Host[State, Message, View, Double]: ...


type Script = Sequence[tuple[int, Sequence[object]]]
"""Moments: the world's time, in ms, and the events that happen then, together."""


def run[State, Message, View](
    program: Machine[State, Message, View, Double],
    script: Script,
    host_class: HostClass = Host,
) -> Host[State, Message, View, Double]:
    """A host that has run `program` through `script`, its clock reading each
    moment's time.
    """
    host = host_class(program, perform=doubles)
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
        host = run(program, script, host_class)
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


TICKS_AND_POKES_TOGETHER: Script = (
    (100, (Tick(7), Poke(), Tick(8))),
    (200, (Poke(), Tick(9), Poke(), Tock(10))),
)

ON_THEN_OFF: Script = (
    (100, (Poke(),)),  # on
    (200, (Tick(1), Tick(2))),
    (300, (Poke(),)),  # off
    (400, (Tick(3),)),  # the source is not running, so no event
)


class DescribePump:
    def it_reconciles_only_what_changed(self):
        host = run(Switch(), ON_THEN_OFF)

        assert host.reconciled == [(Poke,), (Poke, Tick), (Poke,)]
        assert host.drawn == [False, True, False]

    def it_queues_a_result_behind_earlier_events(self):
        performed: list[Double] = []

        def perform(caused: Double, give: Give):
            performed.append(caused)
            doubles(caused, give)

        host = Host(DoublesAtTick(), perform)
        host.happen(Poke(), Tick(7), Tick(8))

        assert performed == [Double(7), Double(8)]
        # Each doubled is a later event, behind the second tick.
        assert host.drawn[-1] == (
            Poke(),
            Sample(time(0), Tick(7)),
            Sample(time(0), Tick(8)),
            Doubled(7, 14),
            Doubled(8, 16),
        )

    def it_holds_the_new_subscriptions_before_it_interprets_what_was_caused(self):
        host = Host(FirstDoubled(ns=(21,)), perform=doubles)

        assert host.drawn == [None, 42]

    def it_gives_a_program_no_event_of_a_class_it_no_longer_holds(self):
        host = Host(FirstDoubled(ns=(1, 2)), perform=doubles)

        assert host.drawn == [None, 2]

    @pytest.mark.parametrize(
        ("both", "messages"),
        [
            pytest.param(
                lambda: as_written_and_reference(Witness(), TICKS_AND_POKES_TOGETHER),
                7,
                id="ticks and pokes together",
            ),
            pytest.param(
                lambda: as_written_and_reference(
                    UntilPoked(), TICKS_AND_POKES_TOGETHER
                ),
                4,
                id="a sample dropped at its turn",
            ),
            pytest.param(
                lambda: as_written_and_reference(Twice(), TICKS_AND_POKES_TOGETHER),
                7,
                id="each subscription held twice",
            ),
            pytest.param(
                lambda: as_written_and_reference(
                    TimesPokesOnceTicked(), ((100, (Tick(1), Poke(), Poke())),)
                ),
                4,
                id="a sample held or dropped by the message before",
            ),
            pytest.param(
                lambda: as_written_and_reference(
                    DoublesAtTick(), ((100, (Tick(1), Poke())),)
                ),
                2,
                id="a result that comes before it is held",
            ),
            pytest.param(
                lambda: as_written_and_reference(FirstDoubled(ns=(1, 2)), ()),
                2,
                id="a cause at the start",
            ),
            pytest.param(
                lambda: as_written_and_reference(
                    TimeAtEveryEvent(), TICKS_AND_POKES_TOGETHER
                ),
                8,
                id="a sample taken at every event, readings among them",
            ),
        ],
    )
    def it_gives_the_program_what_its_reference_gives_it(
        self, both: Callable[[], tuple[Given, Given]], messages: int
    ):
        as_written, reference = both()

        assert len(as_written[0]) == messages
        assert as_written == reference

    @pytest.mark.parametrize(
        "both",
        [
            pytest.param(
                lambda: as_written_and_reference(
                    Witness(), TICKS_AND_POKES_TOGETHER, NoReadingBefore
                ),
                id="no reading just before an event",
            ),
            pytest.param(
                lambda: as_written_and_reference(
                    Witness(), TICKS_AND_POKES_TOGETHER, ClockMovesAtRead
                ),
                id="a read answered with a later reading",
            ),
            pytest.param(
                lambda: as_written_and_reference(
                    TimeAtTickFromAReading(), TICKS_AND_POKES_TOGETHER
                ),
                id="a sample taken up at a reading of its source",
            ),
        ],
    )
    def it_gives_the_program_otherwise_with_a_premise_of_the_relation_broken(
        self, both: Callable[[], tuple[Given, Given]]
    ):
        as_written, reference = both()

        assert as_written != reference
