"""Two trees' rows, compared part by part."""

from collections import Counter
from collections.abc import Iterable, Mapping
from dataclasses import dataclass

from .columns import Row


@dataclass(frozen=True)
class Change:
    """A part's score in the old tree and the new; `None` where it is absent."""

    qualname: str
    old: int | None
    new: int | None

    @property
    def delta(self) -> int:
        return (self.new or 0) - (self.old or 0)


@dataclass(frozen=True)
class Comparison:
    """Each part whose score changed, was added or was removed, largest change
    first; each tree's total and heaviest part; and `shifted`: score moved
    between parts (some part rose or was added, some fell or was removed) while
    the heaviest part did not get lighter."""

    changes: tuple[Change, ...]
    old_total: int
    new_total: int
    old_heaviest: Row | None
    new_heaviest: Row | None
    shifted: bool


def heaviest(rows: Iterable[Row]) -> Row | None:
    """The part with the highest score; of equals, the first by qualname."""
    return min(rows, key=lambda row: (-row.score, row.qualname), default=None)


def compare(old: Iterable[Row], new: Iterable[Row]) -> Comparison:
    """Rows of one qualname (a redefinition, a property's setter) count as one
    part, their scores summed."""
    old, new = list(old), list(new)
    before, after = _by_qualname(old), _by_qualname(new)
    changes = sorted(
        (
            Change(name, before.get(name), after.get(name))
            for name in before.keys() | after.keys()
            if before.get(name) != after.get(name)
        ),
        key=lambda change: (-abs(change.delta), change.qualname),
    )
    old_top, new_top = heaviest(old), heaviest(new)
    rose = any(change.delta > 0 for change in changes)
    fell = any(change.delta < 0 for change in changes)
    lighter = _score(new_top) < _score(old_top)
    return Comparison(
        tuple(changes),
        sum(before.values()),
        sum(after.values()),
        old_top,
        new_top,
        rose and fell and not lighter,
    )


def _by_qualname(rows: Iterable[Row]) -> Mapping[str, int]:
    scores: Counter[str] = Counter()
    for row in rows:
        scores[row.qualname] += row.score
    return scores


def _score(row: Row | None) -> int:
    return 0 if row is None else row.score
