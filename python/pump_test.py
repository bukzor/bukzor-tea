from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import final, override

import pytest

import ask
import canvas
from tea import browser, tea
from tea.reference_test import Tock, Twice, UntilPoked, Witness
from tea.sampling_test import Poke, Tick

type Give = Callable[[object], None]
"""A source gives an event: the pump is given it, if the program holds its class."""


@final
class Host[State, Message, View, Caused]:
    """A test host, made of modules, and knowing no program. Its sources run only
    while the program holds their classes, as a page's keyboard listener, or
    whoever asks the asker, would. A module is caused to do something, and gives
    what follows as events of its own classes.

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
        self.running: Sequence[tea.Each[object]] = ()
        self.reconciled: list[Sequence[tea.Each[object]]] = []
        self.drawn: list[View] = []
        self.pump = tea.Pump(
            program,
            interpret=self.interpret,
            reconcile_subscriptions=self.reconcile,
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

    def reconcile(self, subscriptions: Sequence[tea.Each[object]]) -> None:
        self.running = subscriptions
        self.reconciled.append(subscriptions)

    def give(self, event: object) -> None:
        self.pump.append(tea.Time(self.now))
        if tea.held(event, self.running) is not None:
            self.pump.append(event)

    def happen(self, *events: object) -> None:
        """The world: sources give `events`, together, and the host drains the
        pump.
        """
        for event in events:
            self.give(event)
        self.pump.drain()


def asks(caused: ask.Caused, give: Give) -> None:
    """The asker's host modules: doubling, whose result is a `Doubled`, and
    notes, which do nothing.
    """
    match caused:
        case ask.Double(n):
            give(ask.Doubled(n, 2 * n))
        case ask.Hello() | ask.Log():
            pass


@dataclass(frozen=True)
class FirstDoubled(tea.Machine[int | None, ask.Doubled, int | None, ask.Double]):
    """It causes each of `ns` to be doubled at the start, and keeps the first
    doubled. It holds `Doubled` only until then.
    """

    ns: tuple[int, ...]

    @override
    def init(self) -> tea.Next[int | None, ask.Double]:
        return None, tuple(ask.Double(n) for n in self.ns)

    @override
    def update(
        self, state: int | None, message: ask.Doubled
    ) -> tea.Next[int | None, ask.Double]:
        return message.doubled, ()

    @override
    def subscriptions(self, state: int | None) -> Sequence[tea.Each[ask.Doubled]]:
        return (tea.Each(ask.Doubled),) if state is None else ()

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


type DoublingMessage = tea.Sample[tea.Time, Tick] | Poke | ask.Doubled
type DoublingSeen = tuple[DoublingMessage, ...]


@dataclass(frozen=True)
class DoublesAtTick(
    tea.Machine[DoublingSeen, DoublingMessage, DoublingSeen, ask.Double]
):
    """At the time at each tick it causes 1 to be doubled; once poked, it holds
    each doubled. Its view is every message it was given.
    """

    @override
    def init(self) -> tea.Next[DoublingSeen, ask.Double]:
        return (), ()

    @override
    def update(
        self, seen: DoublingSeen, message: DoublingMessage
    ) -> tea.Next[DoublingSeen, ask.Double]:
        doubles = (ask.Double(1),) if isinstance(message, tea.Sample) else ()
        return (*seen, message), doubles

    @override
    def subscriptions(
        self, seen: DoublingSeen
    ) -> Sequence[tea.Subscription[DoublingMessage]]:
        holds = (tea.Sampled(tea.Time, at=Tick), tea.Each(Poke))
        return (*holds, tea.Each(ask.Doubled)) if Poke() in seen else holds

    @override
    def view(self, seen: DoublingSeen) -> DoublingSeen:
        return seen


type Script = Sequence[tuple[int, Sequence[object]]]
"""Moments: the world's time, in ms, and the events that happen then, together."""


def run[State, Message, View](
    program: tea.Machine[State, Message, View, ask.Caused], script: Script
) -> Host[State, Message, View, ask.Caused]:
    """A host that has run `program` through `script`, its clock reading each
    moment's time.
    """
    host = Host(program, perform=asks)
    for at, events in script:
        host.now = tea.Instant(at)
        host.happen(*events)
    return host


type Given = tuple[list[tea.Record], object]


def given[State, Message, View](
    program: tea.Machine[State, Message, View, ask.Caused], script: Script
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
    program: tea.Machine[State, Message, View, ask.Caused], script: Script
) -> tuple[Given, Given]:
    """What `program` is given, run through `script` as it is written, and as
    its reference.
    """
    monitored = tea.Monitor("given", program)
    return given(monitored, script), given(tea.Reference(monitored), script)


def key(name: str) -> browser.KeyDown:
    return browser.KeyDown(browser.Key(name))


RUN_PAUSE_STEP: Script = (
    (5000, (key("r"),)),  # run
    (5016, (browser.Frame(),)),
    (5032, (browser.Frame(),)),
    (5040, (key(" "),)),  # pause
    (5056, (browser.Frame(),)),  # wait: the source is not running, so no event
    (9000, (key("."),)),  # step, paused
    (9010, (key("r"),)),  # resume: it counts from here
    (9026, (browser.Frame(),)),
)

KEY_AND_FRAME_TOGETHER: Script = (
    (5000, (key("r"),)),
    (5016, (browser.Frame(), key(" "), browser.Frame())),  # one frame, then paused
    (5032, (key("r"), key("."), browser.Frame())),
)

TICKS_AND_POKES_TOGETHER: Script = (
    (100, (Tick(7), Poke(), Tick(8))),
    (200, (Poke(), Tick(9), Poke(), Tock(10))),
)


class DescribePump:
    def it_reconciles_only_what_changed(self):
        host = run(canvas.CANVAS, RUN_PAUSE_STEP)

        keys, time = tea.Each(browser.KeyDown), tea.Each(tea.Time)
        frames = tea.Each(browser.Frame)
        assert host.reconciled == [
            (time, keys),
            (time, keys, frames),
            (time, keys),
            (time, keys, frames),
        ]
        assert [view.shader.time for view in host.drawn] == [0, 16, 32, 40, 56, 72]

    def it_queues_a_result_behind_earlier_events(self):
        performed: list[ask.Caused] = []

        def perform(caused: ask.Caused, give: Give):
            performed.append(caused)
            asks(caused, give)

        host = Host(ask.ASKER, perform)
        host.pump.append(ask.Ask(5))
        host.pump.append(ask.Ask(7))
        host.pump.drain()

        assert performed == [
            ask.Hello(),
            ask.Double(5),
            ask.Log(5),
            ask.Double(7),
            ask.Log(7),
        ]
        # Each doubled is a later event, behind the second ask.
        assert host.drawn == [ask.View(0), ask.View(10), ask.View(24)]

    def it_holds_the_new_subscriptions_before_it_interprets_what_was_caused(self):
        host = Host(FirstDoubled(ns=(21,)), perform=asks)

        assert host.drawn == [None, 42]

    def it_gives_a_program_no_event_of_a_class_it_no_longer_holds(self):
        host = Host(FirstDoubled(ns=(1, 2)), perform=asks)

        assert host.drawn == [None, 2]

    @pytest.mark.parametrize(
        ("both", "messages"),
        [
            pytest.param(
                lambda: as_written_and_reference(canvas.CANVAS, RUN_PAUSE_STEP),
                7,
                id="the canvas, run, paused and stepped",
            ),
            pytest.param(
                lambda: as_written_and_reference(canvas.CANVAS, KEY_AND_FRAME_TOGETHER),
                5,
                id="the canvas, a key and a frame together",
            ),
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
