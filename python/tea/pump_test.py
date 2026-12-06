from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import final, override

import pytest

from tea import tea
from tea.machine_test import Poke, Tick
from tea.reference_test import Tock, Twice, UntilPoked, Witness
from tea.sampling_test import time

type Give = Callable[[object], None]
"""A source gives an event: the pump is given it, if the program holds its class."""


@final
class Host[State, Message, View, Caused]:
    """A test host, made of modules, and knowing no program. Its sources run only
    while the program holds their classes, as a page's keyboard listener would.
    A module is caused to do something, and gives what follows as events of its
    own classes.

    Its clock, the world's, is a dense source: it gives its reading just before
    each event any source gives, whether or not the program holds either, and
    at once when it is read.
    """

    def __init__(
        self,
        program: tea.Machine[State, Message, View, Caused],
        perform: Callable[[Caused, Give], None],
    ):
        self.now = tea.Instant(0)
        self.perform = perform
        self.running: Sequence[tea.Source] = ()
        self.reconciled: list[Sequence[tea.Source]] = []
        self.drawn: list[View] = []
        self.pump = tea.Pump(
            program,
            interpret=self.interpret,
            reconcile_sources=self.reconcile,
            reconcile_view=self.drawn.append,
        )
        self.pump.drain()

    def interpret(self, caused: Caused | tea.Read) -> None:
        match caused:
            case tea.Read(source):
                assert source is tea.Time, source
                self.pump.append(tea.Time(self.now))
            case _:
                self.perform(caused, self.give)

    def reconcile(self, sources: Sequence[tea.Source]) -> None:
        self.running = sources
        self.reconciled.append(sources)

    def give(self, event: object) -> None:
        self.pump.append(tea.Time(self.now))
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
class Switch(tea.Machine[bool, Poke | Tick, bool]):
    """Each poke turns it on or off. It holds ticks only while it is on, and they
    change nothing. Its view is whether it is on.
    """

    @override
    def init(self) -> tea.Next[bool]:
        return False, ()

    @override
    def update(self, on: bool, message: Poke | Tick) -> tea.Next[bool]:
        return (not on if isinstance(message, Poke) else on), ()

    @override
    def subscriptions(self, on: bool) -> Sequence[tea.Each[Poke | Tick]]:
        return (tea.Each(Poke), tea.Each(Tick)) if on else (tea.Each(Poke),)

    @override
    def view(self, on: bool) -> bool:
        return on


@dataclass(frozen=True)
class FirstDoubled(tea.Machine[int | None, Doubled, int | None, Double]):
    """It causes each of `ns` to be doubled at the start, and keeps the first
    doubled. It holds `Doubled` only until then.
    """

    ns: tuple[int, ...]

    @override
    def init(self) -> tea.Next[int | None, Double]:
        return None, tuple(Double(n) for n in self.ns)

    @override
    def update(
        self, state: int | None, message: Doubled
    ) -> tea.Next[int | None, Double]:
        return message.doubled, ()

    @override
    def subscriptions(self, state: int | None) -> Sequence[tea.Each[Doubled]]:
        return (tea.Each(Doubled),) if state is None else ()

    @override
    def view(self, state: int | None) -> int | None:
        return state


type PokedMessage = tea.Sample[tea.Time, Tick] | tea.Sample[tea.Time, Poke] | Poke
type PokedSeen = tuple[PokedMessage, ...]


@dataclass(frozen=True)
class TimesPokesOnceTicked(tea.Machine[PokedSeen, PokedMessage, PokedSeen]):
    """It holds each poke, and the time at each tick; from its first message to
    its second poke, the time at each poke too. Its view is every message it
    was given.
    """

    @override
    def init(self) -> tea.Next[PokedSeen]:
        return (), ()

    @override
    def update(self, seen: PokedSeen, message: PokedMessage) -> tea.Next[PokedSeen]:
        return (*seen, message), ()

    @override
    def subscriptions(
        self, seen: PokedSeen
    ) -> Sequence[tea.Subscription[PokedMessage]]:
        holds = (tea.Sampled(tea.Time, at=Tick), tea.Each(Poke))
        if seen and seen.count(Poke()) < 2:
            return (*holds, tea.Sampled(tea.Time, at=Poke))
        else:
            return holds

    @override
    def view(self, seen: PokedSeen) -> PokedSeen:
        return seen


type DoublingMessage = tea.Sample[tea.Time, Tick] | Poke | Doubled
type DoublingSeen = tuple[DoublingMessage, ...]


@dataclass(frozen=True)
class DoublesAtTick(tea.Machine[DoublingSeen, DoublingMessage, DoublingSeen, Double]):
    """At the time at each tick it causes the tick's number to be doubled; once
    poked, it holds each doubled. Its view is every message it was given.
    """

    @override
    def init(self) -> tea.Next[DoublingSeen, Double]:
        return (), ()

    @override
    def update(
        self, seen: DoublingSeen, message: DoublingMessage
    ) -> tea.Next[DoublingSeen, Double]:
        match message:
            case tea.Sample(_, Tick(n)):
                return (*seen, message), (Double(n),)
            case _:
                return (*seen, message), ()

    @override
    def subscriptions(
        self, seen: DoublingSeen
    ) -> Sequence[tea.Subscription[DoublingMessage]]:
        holds = (tea.Sampled(tea.Time, at=Tick), tea.Each(Poke))
        return (*holds, tea.Each(Doubled)) if Poke() in seen else holds

    @override
    def view(self, seen: DoublingSeen) -> DoublingSeen:
        return seen


type Script = Sequence[tuple[int, Sequence[object]]]
"""Moments: the world's time, in ms, and the events that happen then, together."""


def run[State, Message, View](
    program: tea.Machine[State, Message, View, Double], script: Script
) -> Host[State, Message, View, Double]:
    """A host that has run `program` through `script`, its clock reading each
    moment's time.
    """
    host = Host(program, perform=doubles)
    for at, events in script:
        host.now = tea.Instant(at)
        host.happen(*events)
    return host


type Given = tuple[list[tea.Record], object]


def given[State, Message, View](
    program: tea.Machine[State, Message, View, Double], script: Script
) -> Given:
    """Each call of `update` of the machine monitored as "given", while `program`
    runs through `script`: the state it is given each message in, and what
    follows. And the view the host draws last.

    Not every view drawn: the reference gives several messages at one event, and
    the host draws only the last of them.
    """
    records: list[tea.Record] = []
    with tea.monitoring("given", into=records.append):
        host = run(program, script)
    return [r for r in records if r.function == "update"], host.drawn[-1]


def as_written_and_reference[State, Message, View](
    program: tea.Machine[State, Message, View, Double], script: Script
) -> tuple[Given, Given]:
    """What `program` is given, run through `script` as it is written, and as
    its reference.
    """
    monitored = tea.Monitor("given", program)
    return given(monitored, script), given(tea.Reference(monitored), script)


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
            tea.Sample(time(0), Tick(7)),
            tea.Sample(time(0), Tick(8)),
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
        ],
    )
    def it_gives_the_program_what_its_reference_gives_it(
        self, both: Callable[[], tuple[Given, Given]], messages: int
    ):
        as_written, reference = both()

        assert len(as_written[0]) == messages
        assert as_written == reference
