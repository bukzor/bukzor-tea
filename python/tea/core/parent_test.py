from collections.abc import Sequence
from dataclasses import dataclass
from typing import Literal, override

from .fixtures import Counter, Double, Doubled, Doubling, FirstDoubled, Poke, Tick
from .machine import Each, Machine, Placed, Subscription
from .par import InPlace, MachinePair
from .parent import Parent
from .started import Started

type State = tuple[int, Doubling]
type PartMessage = Placed[Literal[0], Tick] | Placed[Literal[1], Started | Doubled]
type Views = tuple[Placed[Literal[0], int], Placed[Literal[1], int | None]]


@dataclass(frozen=True)
class Poked(Parent[State, Poke, PartMessage, Views, int | None, Double]):
    """A counter and a doubler, behind a poke: at a poke it ticks the counter
    twice and starts the doubler. It shows the sum of what they show.
    """

    @property
    @override
    def parts(self) -> Machine[State, PartMessage, Views, Placed[int, Double]]:
        return MachinePair(Counter(by=1), FirstDoubled(ns=(5,)))

    @override
    def handed(self, message: Poke) -> Sequence[PartMessage]:
        return (Placed(0, Tick(1)), Placed(1, Started()), Placed(0, Tick(2)))

    @override
    def own_subscriptions(self, state: State) -> Sequence[Subscription[Poke]]:
        return (Each(Poke),)

    @override
    def view_of(self, views: Views) -> int | None:
        count, doubled = views
        return None if doubled.value is None else count.value + doubled.value


class DescribeParent:
    def it_hands_each_part_what_it_hands_of_its_own_message_and_joins_the_causes(
        self,
    ):
        poked = Poked()

        state, caused = poked.update(poked.init(), Poke())

        assert state == (2, "started")
        assert list(caused) == [Placed(1, Double(5))]

    def it_hands_its_parts_a_placed_message_as_it_is(self):
        poked = Poked()

        state, _ = poked.update((2, "started"), Placed(1, Doubled(5, 10)))

        assert state == (2, 10)
        assert poked.view(state) == 12

    def it_holds_its_own_then_what_its_parts_hold(self):
        poked = Poked()

        assert poked.subscriptions(poked.init()) == (
            Each(Poke),
            InPlace(0, Each(Tick)),
            InPlace(1, Each(Started)),
        )
