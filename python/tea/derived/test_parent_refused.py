"""What the checker refuses of a parent, each type said by its arguments: a
message handed to a part that does not take it, or at a place past the row's
end; and a view read of the parts that they do not give. Excluded from the
checks: `parent_test.py` has pyright check a copy of it, and expects each call
below refused, and nothing else.
"""

from collections.abc import Sequence

from tea.derived.core import (
    Counter,
    Each,
    FirstDoubled,
    MachinePair,
    Placed,
    Poke,
    Started,
    Subscription,
    Tick,
)
from tea.derived.parent import Parent

ROW = MachinePair(Counter(by=1), FirstDoubled(ns=(5,)))


def holds(_: object) -> Sequence[Subscription[Poke]]:
    return (Each(Poke),)


def refused() -> None:
    _ = Parent(ROW, holds=holds, handed=lambda _: (Placed(1, Tick(1)),), shows=id)
    _ = Parent(ROW, holds=holds, handed=lambda _: (Placed(2, Tick(1)),), shows=id)
    _ = Parent(ROW, holds=holds, handed=lambda _: (), shows=lambda v: v[2])
    _ = Parent(ROW, holds=holds, handed=lambda _: (), shows=lambda v: len(v[0].value))
    _ = Parent(ROW, holds=holds, handed=lambda _: (Started(),), shows=id)
