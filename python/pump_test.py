from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import final, override

import pytest

import ask
import canvas
from tea import browser, tea

type Give = Callable[[tea.Subscription[object], object], None]
"""A source gives a value: an event, if the source runs."""


@final
class Host[State, Message, View, Command: tea.Command]:
    """A test host, made of modules, and knowing no program. Its sources run only
    while the program holds them, as a page's keyboard listener, or whoever asks
    the asker, would. A module performs commands, and what they cause is given at
    the module's own sources.
    """

    def __init__(
        self,
        program: tea.Machine[State, Message, View, Command],
        perform: Callable[[Command, Give], None],
    ):
        self.running: Sequence[tea.Subscription[object]] = ()
        self.reconciled: list[Sequence[tea.Subscription[object]]] = []
        self.drawn: list[View] = []
        self.pump = tea.Pump(
            program,
            interpret=lambda command: perform(command, self.give),
            reconcile_subscriptions=self.reconcile,
            reconcile_view=self.drawn.append,
        )
        self.pump.drain()

    def reconcile(self, subscriptions: Sequence[tea.Subscription[object]]) -> None:
        self.running = subscriptions
        self.reconciled.append(subscriptions)

    def give(self, subscription: tea.Subscription[object], value: object) -> None:
        if subscription in self.running:
            self.pump.append(tea.Event(subscription, value))

    def happen(self, subscription: tea.Subscription[object], value: object) -> None:
        """The world: a source gives `value`, and the host drains the pump."""
        self.give(subscription, value)
        self.pump.drain()


@dataclass
class Clock:
    """A host module: the source `Time`, and the command that reads it."""

    now: int  # the world's clock, in ms

    def perform(self, command: tea.Read, give: Give) -> None:
        assert command.source == tea.Time(), command
        give(tea.Time(), tea.Instant(self.now))


def double(command: ask.Double, give: Give) -> None:
    """A host module: the command `Double`, and the source of its results."""
    give(ask.Doublings(), ask.Doubling(command.n, 2 * command.n))


@dataclass(frozen=True)
class FirstDoubling(
    tea.Machine[
        int | None, tea.Event[ask.Doublings, ask.Doubling], int | None, ask.Double
    ]
):
    """It doubles each of `ns` at the start, and keeps the first doubling. It
    holds `Doublings` only until then.
    """

    ns: tuple[int, ...]

    @override
    def init(self) -> tea.Next[int | None, ask.Double]:
        return None, tuple(ask.Double(n) for n in self.ns)

    @override
    def update(
        self, state: int | None, msg: tea.Event[ask.Doublings, ask.Doubling]
    ) -> tea.Next[int | None, ask.Double]:
        return msg.value.double, ()

    @override
    def subscriptions(self, state: int | None) -> Sequence[ask.Doublings]:
        return (ask.Doublings(),) if state is None else ()

    @override
    def view(self, state: int | None) -> int | None:
        return state


class DescribePump:
    def it_reconciles_only_what_changed(self):
        clock = Clock(now=5000)
        host = Host(canvas.CANVAS, perform=clock.perform)

        def press(key: str, at: int):
            clock.now = at
            host.happen(browser.KeyDowns(), browser.Key(key))

        def frame(at: int):
            clock.now = at
            host.happen(browser.Frames(), None)

        press("r", at=5000)  # run
        frame(at=5016)
        frame(at=5032)
        press(" ", at=5040)  # pause
        frame(at=5056)  # wait: the source is not running, so no event
        press(".", at=9000)  # step, paused
        press("r", at=9010)  # resume: it counts from here
        frame(at=9026)

        keys, time, frames = browser.KeyDowns(), tea.Time(), browser.Frames()
        assert host.reconciled == [
            (keys, time),
            (keys, time, frames),
            (keys, time),
            (keys, time, frames),
        ]
        assert [view.shader.time for view in host.drawn] == [0, 16, 32, 40, 56, 72]

    def it_queues_a_result_behind_earlier_events(self):
        performed: list[ask.Command] = []

        def perform(command: ask.Command, give: Give):
            performed.append(command)
            match command:
                case ask.Double():
                    double(command, give)
                case ask.Hello() | ask.Log():
                    pass

        host = Host(ask.ASKER, perform)
        host.pump.append(tea.Event(ask.Asks(), 5))
        host.pump.append(tea.Event(ask.Asks(), 7))
        host.pump.drain()

        assert performed == [
            ask.Hello(),
            ask.Double(5),
            ask.Log(5),
            ask.Double(7),
            ask.Log(7),
        ]
        # Each doubling is a later event, behind the second ask.
        assert host.drawn == [ask.View(0), ask.View(10), ask.View(24)]

    def it_holds_the_new_subscriptions_before_it_performs_the_commands(self):
        host = Host(FirstDoubling(ns=(21,)), perform=double)

        assert host.drawn == [None, 42]

    def it_gives_a_program_no_event_of_a_subscription_it_no_longer_holds(self):
        host = Host(FirstDoubling(ns=(1, 2)), perform=double)

        assert host.drawn == [None, 2]


class DescribeStep:
    def it_refuses_a_value_its_subscription_does_not_give(self):
        state, _ = tea.step(ask.ASKER, tea.UNSTARTED, None)

        with pytest.raises(AssertionError, match="Asks"):
            _ = tea.step(ask.ASKER, state, tea.Event(ask.Asks(), "5"))
