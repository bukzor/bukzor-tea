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
        perform: Callable[[Caused, Give], None],
    ):
        self.running: Sequence[type[object]] = ()
        self.reconciled: list[Sequence[type[object]]] = []
        self.drawn: list[View] = []
        self.pump = tea.Pump(
            program,
            interpret=lambda caused: perform(caused, self.give),
            reconcile_subscriptions=self.reconcile,
            reconcile_view=self.drawn.append,
        )
        self.pump.drain()

    def reconcile(self, subscriptions: Sequence[type[object]]) -> None:
        self.running = subscriptions
        self.reconciled.append(subscriptions)

    def give(self, event: object) -> None:
        if tea.is_held(event, self.running):
            self.pump.append(event)

    def happen(self, event: object) -> None:
        """The world: a source gives `event`, and the host drains the pump."""
        self.give(event)
        self.pump.drain()


@dataclass
class Clock:
    """A host module: the world's clock, and reading it."""

    now: int  # the world's clock, in ms

    def perform(self, read: tea.Read, give: Give) -> None:
        assert read.source is tea.Time, read
        give(tea.Time(tea.Instant(self.now)))


def double(caused: ask.Double, give: Give) -> None:
    """A host module: doubling, whose result is a `Doubled`."""
    give(ask.Doubled(caused.n, 2 * caused.n))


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
    def subscriptions(self, state: int | None) -> Sequence[type[ask.Doubled]]:
        return (ask.Doubled,) if state is None else ()

    @override
    def view(self, state: int | None) -> int | None:
        return state


class DescribePump:
    def it_reconciles_only_what_changed(self):
        clock = Clock(now=5000)
        host = Host(canvas.CANVAS, perform=clock.perform)

        def press(key: str, at: int):
            clock.now = at
            host.happen(browser.KeyDown(browser.Key(key)))

        def frame(at: int):
            clock.now = at
            host.happen(browser.Frame())

        press("r", at=5000)  # run
        frame(at=5016)
        frame(at=5032)
        press(" ", at=5040)  # pause
        frame(at=5056)  # wait: the source is not running, so no event
        press(".", at=9000)  # step, paused
        press("r", at=9010)  # resume: it counts from here
        frame(at=9026)

        keys, time, frames = browser.KeyDown, tea.Time, browser.Frame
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
            match caused:
                case ask.Double():
                    double(caused, give)
                case ask.Hello() | ask.Log():
                    pass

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
        host = Host(FirstDoubled(ns=(21,)), perform=double)

        assert host.drawn == [None, 42]

    def it_gives_a_program_no_event_of_a_class_it_no_longer_holds(self):
        host = Host(FirstDoubled(ns=(1, 2)), perform=double)

        assert host.drawn == [None, 2]


class DescribeStep:
    def it_drops_an_event_of_a_class_the_program_does_not_hold(self):
        state, _ = tea.step(ask.ASKER, tea.UNSTARTED, None)
        state, output = tea.step(ask.ASKER, state, ask.Double(1))

        assert (state, output.caused) == (0, ())

    def it_checks_the_arguments_of_a_sampled_subscription(self):
        at_frame = tea.Sampled(tea.Time(tea.Instant(1)), browser.Frame())

        assert tea.is_held(at_frame, (canvas.TimeAtFrame,))
        assert not tea.is_held(at_frame, (canvas.TimeAtKeyDown,))
