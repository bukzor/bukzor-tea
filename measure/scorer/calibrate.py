"""How the measures rank the labelled pairs."""

from collections.abc import Iterable, Mapping
from dataclasses import dataclass

from .columns import Row
from .compare import heaviest
from .pairs import Pair


@dataclass(frozen=True)
class Judgment:
    """A pair's measures at each revision, and the side the owner judged
    simpler."""

    pair: Pair
    before: Mapping[str, int]
    after: Mapping[str, int]

    @property
    def right(self) -> Mapping[str, bool]:
        """Per measure, whether it ranks the pair in the owner's direction: the
        simpler side strictly lower. A tie is not right."""
        simpler, other = (
            (self.before, self.after)
            if self.pair.simpler == "before"
            else (self.after, self.before)
        )
        return {name: simpler[name] < other[name] for name in simpler}


def measures(rows: Iterable[Row]) -> Mapping[str, int]:
    """A tree's measures: each column summed over its parts, `score` the total,
    and `heaviest` the heaviest part's score."""
    rows = list(rows)
    totals: dict[str, int] = {}
    for row in rows:
        for name, value in row.columns.items():
            totals[name] = totals.get(name, 0) + value
    top = heaviest(rows)
    return totals | {
        "score": sum(row.score for row in rows),
        "heaviest": 0 if top is None else top.score,
    }


def judge(pair: Pair, before: Iterable[Row], after: Iterable[Row]) -> Judgment:
    return Judgment(pair, measures(before), measures(after))


def tally(judgments: Iterable[Judgment]) -> Mapping[str, int]:
    """Per measure, how many pairs it ranks rightly."""
    counts: dict[str, int] = {}
    for judgment in judgments:
        for name, right in judgment.right.items():
            counts[name] = counts.get(name, 0) + right
    return counts
