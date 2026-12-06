from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import final, override

import ask
import canvas
from tea import browser, tea

type Give = Callable[[object], None]
"""A source gives an event: the pump is given it, if the program holds its class."""


@final
class Host[State, Message, View, Caused]:
    """A test host, made of modules, and knowing no program. Its sources run only
    while the program holds their classes, as a page's keyboard listener, or
    whoever asks the asker, would. A module is caused to do something, and gives
    what follows as events of its own classes.
    """

    def __init__(
        self,
        program: tea.Machine[State, Message, View, Caused],
        perform: Callable[[Caused | tea.Read, Give], None],
    ):
        self.running: Sequence[tea.Each[object]] = ()
        self.reconciled: list[Sequence[tea.Each[object]]] = []
        self.drawn: list[View] = []
        self.pump = tea.Pump(
            program,
            interpret=lambda caused: perform(caused, self.give),
            reconcile_subscriptions=self.reconcile,
            reconcile_view=self.drawn.append,
        )
        self.pump.drain()

    def reconcile(self, subscriptions: Sequence[tea.Each[object]]) -> None:
        self.running = subscriptions
        self.reconciled.append(subscriptions)

    def give(self, event: object) -> None:
        if tea.held(event, self.running) is not None:
            self.pump.append(event)

    def happen(self, *events: object) -> None:
        """The world: sources give `events`, together, and the host drains the
        pump.
        """
        for event in events:
            self.give(event)
        self.pump.drain()


@dataclass
class WorldClock:
    """A host module: the world's clock, and reading it."""

    now: tea.Instant

    def perform(self, read: tea.Read, give: Give) -> None:
        assert read.source is tea.Time, read
        give(tea.Time(self.now))


def asks(caused: ask.Caused | tea.Read, give: Give) -> None:
    """The asker's host modules: doubling, whose result is a `Doubled`, and
    notes, which do nothing. It reads nothing: the asker holds no `Sampled`.
    """
    match caused:
        case ask.Double(n):
            give(ask.Doubled(n, 2 * n))
        case ask.Hello() | ask.Log():
            pass
        case tea.Read():
            raise AssertionError(caused)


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


type Script = Sequence[tuple[int, Sequence[object]]]
"""Moments: the world's time, in ms, and the events that happen then, together."""


def run[State, Message, View](
    program: tea.Machine[State, Message, View, tea.Read], script: Script
) -> Host[State, Message, View, tea.Read]:
    """A host that has run `program` through `script`, its clock reading each
    moment's time.
    """
    clock = WorldClock(now=tea.Instant(0))
    host = Host(program, perform=clock.perform)
    for at, events in script:
        clock.now = tea.Instant(at)
        host.happen(*events)
    return host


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
        performed: list[ask.Caused | tea.Read] = []

        def perform(caused: ask.Caused | tea.Read, give: Give):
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
