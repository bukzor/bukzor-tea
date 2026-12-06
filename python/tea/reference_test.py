from collections.abc import Sequence
from dataclasses import dataclass
from typing import override

from tea import tea
from tea.machine_test import Poke, Tick
from tea.sampling_test import TimeAtTick, time

type Message = TimeAtTick | Poke


@dataclass(frozen=True)
class Tock(Tick):
    """A tick of another kind."""


type Seen = tuple[Message, ...]


@dataclass(frozen=True)
class Witness(tea.Machine[Seen, Message, Seen]):
    """It sees the time at each tick, and each poke. Its view is every message
    it was given, in order.
    """

    @override
    def init(self) -> tea.Next[Seen]:
        return (), ()

    @override
    def update(self, seen: Seen, message: Message) -> tea.Next[Seen]:
        return (*seen, message), ()

    @override
    def subscriptions(self, seen: Seen) -> Sequence[tea.Subscription[Message]]:
        return (tea.Sampled(tea.Time, at=Tick), tea.Each(Poke))

    @override
    def view(self, seen: Seen) -> Seen:
        return seen


@dataclass(frozen=True)
class UntilPoked(Witness):
    """A witness that holds the time at each tick only until it is poked."""

    @override
    def subscriptions(self, seen: Seen) -> Sequence[tea.Subscription[Message]]:
        return (tea.Each(Poke),) if Poke() in seen else super().subscriptions(seen)


@dataclass(frozen=True)
class Twice(Witness):
    """A witness that holds each of its subscriptions twice, and the time at each
    tock as well: a tock is a tick.
    """

    @override
    def subscriptions(self, seen: Seen) -> Sequence[tea.Subscription[Message]]:
        holds = super().subscriptions(seen)
        return (*holds, *holds, tea.Sampled[tea.Time, Tick](tea.Time, at=Tock))


class DescribeReference:
    def it_holds_each_source_its_subscriptions_name(self):
        program = tea.Reference(Witness())
        state, _ = program.init()

        assert program.subscriptions(state) == (
            tea.Each(tea.Time),
            tea.Each(Tick),
            tea.Each(Poke),
        )

    def it_gives_what_its_subscriptions_give_each_once_in_order(self):
        program = tea.Reference(Twice())
        state, _ = tea.step(program, tea.UNSTARTED, None)
        for event in (time(100), Tick(7), Poke(), time(200), Tock(8)):
            state, _ = tea.step(program, state, event)

        assert program.view(state) == (
            tea.Sample(time(100), Tick(7)),
            Poke(),
            tea.Sample(time(200), Tock(8)),
        )
