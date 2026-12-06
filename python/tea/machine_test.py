from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from typing import override

from .machine import Each, Machine, Mealy, Next, Subscription


@dataclass(frozen=True)
class Tick:
    """A numbered tick."""

    n: int


@dataclass(frozen=True)
class Poke:
    """A poke, which carries nothing."""


@dataclass(frozen=True)
class Counter(Machine[int, Tick, int]):
    """It counts ticks, `by` at a time. Its view is the count."""

    by: int

    @override
    def init(self) -> Next[int]:
        return 0, ()

    @override
    def update(self, count: int, tick: Tick) -> Next[int]:
        return count + self.by, ()

    @override
    def subscriptions(self, count: int) -> Sequence[Each[Tick]]:
        return (Each(Tick),)

    @override
    def view(self, count: int) -> int:
        return count


def given[Message](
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


class DescribeEach:
    def it_gives_at_each_event_just_what_it_matches(self):
        each, events = Each(Tick), (Tick(1), Poke(), Tick(2))

        assert given(each, events) == [Tick(1), Tick(2)]
        assert given(each, events) == [
            m for e in events if (m := each.match(e)) is not None
        ]
