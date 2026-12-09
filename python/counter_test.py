import subprocess
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Literal, Never, override

import counter
from tea import hosting, tea, testing

type Counted = tuple[counter.Button, int, counter.Button]
type Two = tuple[tea.Placed[Literal[0], Counted], tea.Placed[Literal[1], Counted]]
type TwoMessage = (
    tea.Placed[Literal[0], counter.Message] | tea.Placed[Literal[1], counter.Message]
)
type NoCause = tea.Placed[Literal[0], Never] | tea.Placed[Literal[1], Never]


class DescribeCounter:
    def it_counts_each_click_up_or_down_between_its_buttons(self):
        clicks = (counter.Increment(), counter.Increment(), counter.Decrement())

        world = testing.run(counter.Counter(), ((0, clicks),))

        minus, count, plus = world.shown[-1]
        assert count == 1
        assert (minus, plus) == (
            counter.Button("-", counter.Decrement()),
            counter.Button("+", counter.Increment()),
        )


def counts(two: Two) -> tuple[int, int]:
    first, second = two
    return first.value[1], second.value[1]


class DescribeTwoSideBySide:
    """An arena gives what a view names through the `give` that `within` hands
    it, at each place it passes on the way to it.
    """

    def it_counts_a_click_of_the_firsts_plus_in_the_first_alone(self):
        world = testing.World[Two]()
        host = hosting.Host(
            hosting.Running(tea.MachinePair(counter.Counter(), counter.Counter())),
            hosting.NOBODY,
            world.performer,
        )
        first, _ = world.shown[-1]

        (_, _, plus), give = first.within(host.give)
        give(plus.clicked)

        assert counts(world.shown[-1]) == (1, 0)

    def it_counts_an_input_in_no_place_in_both_as_the_world_gives_it(self):
        both = tea.MachinePair(counter.Counter(), counter.Counter())

        world = testing.run(both, ((0, (counter.Increment(),)),))

        assert counts(world.shown[-1]) == (1, 1)

    def it_counts_a_click_of_the_middle_of_three_in_it_alone(self):
        three = tea.MachinePair(
            counter.Counter(), tea.MachinePair(counter.Counter(), counter.Counter())
        )
        world = testing.World[
            tuple[tea.Placed[Literal[0], Counted], tea.Placed[Literal[1], Two]]
        ]()
        host = hosting.Host(hosting.Running(three), hosting.NOBODY, world.performer)
        _, rest = world.shown[-1]

        (middle, _), give = rest.within(host.give)
        (_, _, plus), give = middle.within(give)
        give(plus.clicked)

        left, rest = world.shown[-1]
        assert (left.value[1], *counts(rest.value)) == (0, 1, 0)

    def it_counts_a_click_of_the_middle_of_a_row_of_three_in_it_alone(self):
        three = tea.MachineParallel(
            counter.Counter(), counter.Counter(), counter.Counter()
        )
        world = testing.World[
            tuple[
                tea.Placed[Literal[0], Counted],
                tea.Placed[Literal[1], Counted],
                tea.Placed[Literal[2], Counted],
            ]
        ]()
        host = hosting.Host(hosting.Running(three), hosting.NOBODY, world.performer)
        _, middle, _ = world.shown[-1]

        (_, _, plus), give = middle.within(host.give)
        give(plus.clicked)

        assert [v.value[1] for v in world.shown[-1]] == [0, 1, 0]


@dataclass(frozen=True)
class Board:
    """Two counters' views, laid out by a parent: the second's on the left."""

    left: tea.Placed[Literal[1], Counted]
    right: tea.Placed[Literal[0], Counted]


@dataclass(frozen=True)
class Swapped(tea.Machine[tuple[int, int], TwoMessage, Board, NoCause]):
    """Two counters side by side, held by hand; it shows them swapped."""

    @property
    def parts(self):
        return tea.MachinePair(counter.Counter(), counter.Counter())

    @override
    def init(self) -> tuple[int, int]:
        return self.parts.init()

    @override
    def update(
        self, state: tuple[int, int], message: TwoMessage
    ) -> tea.Next[tuple[int, int], NoCause]:
        return self.parts.update(state, message)

    @override
    def subscriptions(
        self, state: tuple[int, int]
    ) -> Sequence[tea.Subscription[TwoMessage]]:
        return self.parts.subscriptions(state)

    @override
    def view(self, state: tuple[int, int]) -> Board:
        first, second = self.parts.view(state)
        return Board(left=second, right=first)


DROPS_THE_PLACES = """
from dataclasses import dataclass

from counter_test import Counted, Swapped


@dataclass(frozen=True)
class Unplaced:
    left: Counted
    right: Counted


def view(parent: Swapped, state: tuple[int, int]) -> Unplaced:
    first, second = parent.parts.view(state)
    return Unplaced(left=second, right=first)
"""
"""A parent's view that forgets its parts' places."""


class DescribeAParentThatLaysOutTwo:
    def it_counts_a_click_of_the_plus_on_the_left_in_that_one_alone(self):
        world = testing.World[Board]()
        host = hosting.Host(hosting.Running(Swapped()), hosting.NOBODY, world.performer)

        (_, _, plus), give = world.shown[-1].left.within(host.give)
        give(plus.clicked)

        board = world.shown[-1]
        assert (board.left.value[1], board.right.value[1]) == (1, 0)

    def it_counts_it_in_both_if_the_arena_unwraps_by_value_unchecked(self):
        world = testing.World[Board]()
        host = hosting.Host(hosting.Running(Swapped()), hosting.NOBODY, world.performer)

        host.give(world.shown[-1].left.value[2].clicked)

        board = world.shown[-1]
        assert (board.left.value[1], board.right.value[1]) == (1, 1)

    def it_is_refused_by_the_checker_forgetting_a_place(self, tmp_path: Path):
        dropped = tmp_path / "dropped.py"
        _ = dropped.write_text(DROPS_THE_PLACES)
        checked = subprocess.run(
            ("basedpyright", str(dropped)),
            cwd=Path(__file__).parent,
            capture_output=True,
            text=True,
            check=False,
        )

        assert checked.stdout.count("is not assignable to") == 2, checked.stdout

    def it_counts_it_alone_beside_a_counter(self):
        world = testing.World[
            tuple[tea.Placed[Literal[0], Board], tea.Placed[Literal[1], Counted]]
        ]()
        host = hosting.Host(
            hosting.Running(tea.MachinePair(Swapped(), counter.Counter())),
            hosting.NOBODY,
            world.performer,
        )
        board, _ = world.shown[-1]

        board, give = board.within(host.give)
        (_, _, plus), give = board.left.within(give)
        give(plus.clicked)

        board, beside = world.shown[-1]
        left, right = board.value.left, board.value.right
        assert (left.value[1], right.value[1], beside.value[1]) == (1, 0, 0)


type MinusPlus = tuple[counter.Button, counter.Button]


@dataclass(frozen=True)
class Buttons(tea.Machine[int, counter.Message, MinusPlus]):
    """A count shown only on its two buttons: its own view is a pair."""

    @override
    def init(self) -> int:
        return counter.Counter().init()

    @override
    def update(self, count: int, message: counter.Message) -> tea.Next[int]:
        return counter.Counter().update(count, message)

    @override
    def subscriptions(self, count: int) -> Sequence[tea.Each[counter.Message]]:
        return counter.Counter().subscriptions(count)

    @override
    def view(self, count: int) -> MinusPlus:
        return (
            counter.Button(str(count), counter.Decrement()),
            counter.Button("+", counter.Increment()),
        )


class DescribeAMachineAloneShowingAPair:
    def it_counts_a_click_of_its_second_button(self):
        world = testing.World[MinusPlus]()
        host = hosting.Host(hosting.Running(Buttons()), hosting.NOBODY, world.performer)

        host.give(world.shown[-1][1].clicked)

        assert world.shown[-1][0].label == "1"

    def it_counts_it_alone_beside_a_counter(self):
        world = testing.World[
            tuple[tea.Placed[Literal[0], MinusPlus], tea.Placed[Literal[1], Counted]]
        ]()
        host = hosting.Host(
            hosting.Running(tea.MachinePair(Buttons(), counter.Counter())),
            hosting.NOBODY,
            world.performer,
        )
        pair, _ = world.shown[-1]

        (_, plus), give = pair.within(host.give)
        give(plus.clicked)

        pair, beside = world.shown[-1]
        assert (pair.value[0].label, beside.value[1]) == ("1", 0)
