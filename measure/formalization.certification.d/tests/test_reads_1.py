"""READS_1: packet reads-1, six pairs built after READS froze, counted blind,
predicted by READS and by the cone of the 55 (held-out 0fce043, sealed at
7969b35), then judged (held-out 41b7a71). Every agreement is predicted.
"""

import csv
import json
from collections import Counter
from collections.abc import Mapping
from typing import cast

from snapshot_judged import Row, counted

from .test_eight_predicted import verdict
from .test_price_cone import COUNTS, DATA, FROM_SCORER, FROM_STRUCTURE, SEVEN, Counts
from .test_price_cone import cone_of

PACKET = DATA.parent / "test/examples/reads-1"
BLIND = ("counts.X.tsv", "counts.Y.tsv")

# a and b as the packet's directories hold them; the owner's `packet/` A and
# B unblinded by its `KEY.md`. Pair 5's verdict turns on its callers.
JUDGED = {
    # a: two functions, one per job; b: one returning both
    "bundle-or-split--3-users-need-both--library": "a",
    # a: `__all__` lists one; b: all three
    "all-lists-three-or-one--library": "tie",
    # a: two functions; b: one with a flag
    "two-functions-or-one-with-flag--library": "a",
    # a: four steps, each its own function; b: one function
    "four-steps-whole-or-split--whole-codebase": "a",
    # a: without the composer; b: with it
    "with-or-without-composer--library": "depends",
    # a: a bare rate; b: a named one
    "named-or-bare--1-site--library": "b",
}


def rows(blind: str) -> Mapping[str, Mapping[str, str]]:
    with (PACKET / blind).open() as file:
        return {row["pair"]: row for row in csv.DictReader(file, delimiter="\t")}


def by_reads(blind: str) -> Mapping[str, str]:
    """The side read less, or `tie` where the sides read alike (width 1)."""
    found: dict[str, str] = {}
    for pair, row in rows(blind).items():
        difference = int(row["reads_a"]) - int(row["reads_b"])
        found[pair] = "b" if difference > 0 else "a" if difference < 0 else "tie"
    return found


def margin(pair: str, row: Mapping[str, str]) -> Counts:
    sides = {side: Counter[str]() for side in "ab"}
    for side, total in sides.items():
        found = cast(
            "list[Row]", json.loads((PACKET / pair / side / "rows.json").read_text())
        )
        scored = counted(found)
        for column, feature in FROM_SCORER.items():
            total[feature] += scored.get(column, 0)
        for column, feature in FROM_STRUCTURE.items():
            total[feature] += int(row[f"{column}_{side}"])
        total["traced"] = int(row[f"untold_{side}"])
    return {f: sides["a"][f] - sides["b"][f] for f in sorted(SEVEN)}


def by_cone(blind: str) -> Mapping[str, set[str]]:
    """The readings the cone of the 55 allows, by every pairing of counts."""
    found: dict[str, set[str]] = {}
    for pair, row in rows(blind).items():
        for structure, count in COUNTS:
            counts, pairs = cone_of(structure, count)
            found.setdefault(pair, set()).update(
                verdict(counts, pairs, margin(pair, row)).split(" or ")
            )
    return found


def test_reads_1():
    """READS, by both counts: right on the bundle and the flag; wrong on
    `__all__`, the four chained steps and the named rate."""
    for blind in BLIND:
        found = by_reads(blind)
        right = {p for p, v in JUDGED.items() if found[p] == v}
        wrong = {p for p, v in JUDGED.items() if v != "depends" and found[p] != v}
        assert right == {
            "bundle-or-split--3-users-need-both--library",
            "two-functions-or-one-with-flag--library",
        }
        assert wrong == {
            "all-lists-three-or-one--library",
            "four-steps-whole-or-split--whole-codebase",
            "named-or-bare--1-site--library",
        }


def test_reads_1__cone():
    """The cone, by both counts and every pairing: forced and right on the
    bundle, `__all__` and the named rate; excluding the flag's two
    functions; open on the four steps."""
    for blind in BLIND:
        found = by_cone(blind)
        forced = {p for p, v in found.items() if len(v) == 1}
        right = {p for p in forced if found[p] == {JUDGED[p]}}
        assert right == {
            "bundle-or-split--3-users-need-both--library",
            "all-lists-three-or-one--library",
            "named-or-bare--1-site--library",
        }
        assert found["two-functions-or-one-with-flag--library"] == {"b", "tie"}
        assert found["four-steps-whole-or-split--whole-codebase"] == {"a", "b", "tie"}
