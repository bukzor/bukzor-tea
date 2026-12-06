from collections.abc import Sequence
from dataclasses import dataclass
from typing import override

from .host import Time
from .loop import UNSTARTED, step
from .machine import Each, Machine, Next, Subscription
from .machine_test import Poke, Tick
from .reference import Reference
from .sampling import Sample, Sampled
from .sampling_test import TimeAtTick, time

type Message = TimeAtTick | Poke


@dataclass(frozen=True)
class Tock(Tick):
    """A tick of another kind."""


type Seen = tuple[Message, ...]


@dataclass(frozen=True)
class Witness(Machine[Seen, Message, Seen]):
    """It sees the time at each tick, and each poke. Its view is every message
    it was given, in order.
    """

    @override
    def init(self) -> Next[Seen]:
        return (), ()

    @override
    def update(self, seen: Seen, message: Message) -> Next[Seen]:
        return (*seen, message), ()

    @override
    def subscriptions(self, seen: Seen) -> Sequence[Subscription[Message]]:
        return (Sampled(Time, at=Tick), Each(Poke))

    @override
    def view(self, seen: Seen) -> Seen:
        return seen


@dataclass(frozen=True)
class UntilPoked(Witness):
    """A witness that holds the time at each tick only until it is poked."""

    @override
    def subscriptions(self, seen: Seen) -> Sequence[Subscription[Message]]:
        return (Each(Poke),) if Poke() in seen else super().subscriptions(seen)


@dataclass(frozen=True)
class Twice(Witness):
    """A witness that holds each of its subscriptions twice, and the time at each
    tock as well: a tock is a tick.
    """

    @override
    def subscriptions(self, seen: Seen) -> Sequence[Subscription[Message]]:
        holds = super().subscriptions(seen)
        return (*holds, *holds, Sampled[Time, Tick](Time, at=Tock))


class DescribeReference:
    def it_holds_each_source_its_subscriptions_name(self):
        program = Reference(Witness())
        state, _ = program.init()

        assert program.subscriptions(state) == (
            Each(Time),
            Each(Tick),
            Each(Poke),
        )

    def it_gives_what_its_subscriptions_give_each_once_in_order(self):
        program = Reference(Twice())
        state, _ = step(program, UNSTARTED, None)
        for event in (time(100), Tick(7), Poke(), time(200), Tock(8)):
            state, _ = step(program, state, event)

        assert program.view(state) == (
            Sample(time(100), Tick(7)),
            Poke(),
            Sample(time(200), Tock(8)),
        )
