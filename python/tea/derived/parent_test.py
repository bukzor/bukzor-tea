import shutil
import subprocess
from pathlib import Path
from typing import Literal, Never, assert_type

from .core import (
    Counter,
    Double,
    Doubled,
    Doubling,
    Each,
    FirstDoubled,
    InPlace,
    MachinePair,
    Placed,
    Poke,
    Started,
    Tick,
)
from .parent import Parent

POKED = Parent(
    MachinePair(Counter(by=1), FirstDoubled(ns=(5,))),
    holds=lambda _: (Each(Poke),),
    handed=lambda _: (Placed(0, Tick(1)), Placed(1, Started()), Placed(0, Tick(2))),
    shows=lambda views: (
        None if views[1].value is None else views[0].value + views[1].value
    ),
)
"""A counter and a doubler, behind a poke: at a poke it ticks the counter twice
and starts the doubler. It shows the sum of what they show.
"""


class DescribeParent:
    def it_hands_each_part_what_it_hands_of_its_own_message_and_joins_the_causes(
        self,
    ):
        state, caused = POKED.update(POKED.init(), Poke())

        assert state == (2, "started")
        assert list(caused) == [Placed(1, Double(5))]

    def it_hands_its_parts_a_placed_message_as_it_is(self):
        state, _ = POKED.update((2, "started"), Placed(1, Doubled(5, 10)))

        assert state == (2, 10)
        assert POKED.view(state) == 12

    def it_holds_its_own_then_what_its_parts_hold(self):
        assert POKED.subscriptions(POKED.init()) == (
            Each(Poke),
            InPlace(0, Each(Tick)),
            InPlace(1, Each(Started)),
        )

    def it_is_typed_by_the_arguments_it_is_made_of(self):
        _ = assert_type(
            POKED,
            Parent[
                tuple[int, Doubling],
                Poke,
                Placed[Literal[0], Tick] | Placed[Literal[1], Started | Doubled],
                tuple[Placed[Literal[0], int], Placed[Literal[1], int | None]],
                int | None,
                Placed[Literal[0], Never] | Placed[Literal[1], Double],
            ],
        )


REFUSED = Path(__file__).with_name("test_parent_refused.py")
"""What the checker is expected to refuse."""


class DescribeWhatTheCheckerRefusesOfAParent:
    def it_refuses_each_call_of_test_parent_refused(self, tmp_path: Path):
        refused = shutil.copy(REFUSED, tmp_path)
        checked = subprocess.run(
            ("basedpyright", refused),
            cwd=REFUSED.parents[2],
            capture_output=True,
            text=True,
            check=False,
        )

        lines = list(enumerate(REFUSED.read_text().splitlines(), start=1))
        calls = [n for n, line in lines if line.startswith("    _ = ")]
        refused = [n for n, _ in lines if f"{REFUSED.name}:{n}:" in checked.stdout]
        assert refused == calls, checked.stdout
        assert checked.stdout.count(" - error: ") == len(calls), checked.stdout
