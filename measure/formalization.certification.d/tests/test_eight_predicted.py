"""EIGHT_PREDICTED: the cone's verdicts on the eight held-out pairs of
`measure/test/examples/held-out/`, committed before the owner judges them.

A pair is the scorer's part, case and use (`held_out.tsv`, by
`snapshot_judged.py` at d4e6160) and one of two blind counts by the rules
frozen at 75838a3 (`held_out.counts.X.tsv`, `.Y.tsv`). Its verdict is asked
of the cone of the 55 by each of their four pairings of blind counts.
"""

import csv
from collections import Counter
from collections.abc import Mapping

from .test_price_cone import (
    COUNTS,
    DATA,
    FROM_SCORER,
    FROM_STRUCTURE,
    SEVEN,
    Counts,
    cone_of,
    standing,
)

BLIND = ("held_out.counts.X.tsv", "held_out.counts.Y.tsv")


def margins(blind: str) -> Mapping[str, Counts]:
    """Each pair's seven counts, side a less side b."""
    scored: dict[str, dict[str, Counter[str]]] = {}
    with (DATA / "held_out.tsv").open() as file:
        for row in csv.DictReader(file, delimiter="\t"):
            side = scored.setdefault(row["pair"], {}).setdefault(row["side"], Counter())
            side[row["feature"]] += int(row["count"])
    result: dict[str, Counts] = {}
    with (DATA / blind).open() as file:
        for row in csv.DictReader(file, delimiter="\t"):
            pair = row["pair"]
            found = {side: Counter[str]() for side in "ab"}
            for side, total in found.items():
                for column, feature in FROM_SCORER.items():
                    total[feature] += scored[pair][side][column]
                for column, feature in FROM_STRUCTURE.items():
                    total[feature] += int(row[f"{column}_{side}"])
                total["traced"] = int(row[f"untold_{side}"])
            result[pair] = {f: found["a"][f] - found["b"][f] for f in sorted(SEVEN)}
    return result


def verdict(counts: Mapping[str, Counts], pairs: set[str], margin: Counts) -> str:
    """The side simpler at every price in the cone; a side never simpler; a
    tie, where nothing counted differs; or open."""
    if not any(margin.values()):
        return "tie"
    against = {f: -n for f, n in margin.items()}
    a_costs, b_costs = standing(counts, pairs, margin), standing(counts, pairs, against)
    if a_costs == "forced":
        return "b"
    if b_costs == "forced":
        return "a"
    if b_costs == "contradicted":
        return "b or tie"
    if a_costs == "contradicted":
        return "a or tie"
    return "open"


# a and b as `measure/test/examples/held-out/` holds them
PREDICTED = {
    # a: two jobs, each returned by its own function; b: both returned by one
    "bundle-or-split--3-users-need-both": {"a"},
    # a: a rate written as a bare number; b: named by a module constant
    "named-or-bare--1-site": {"b"},
    # a: the callee adds to the first result; b: the composer adds the two
    "sum-in-composer-or-callee": {"tie", "b or tie"},
    # a: one function; b: split, with a composer
    "whole-or-split--2x2-chained": {"a"},
    # a: split; b: one function
    "whole-or-split--2x2-one-parameter": {"b"},
    # a: one function; b: split
    "whole-or-split--2x2-one-record": {"a"},
    # a: split; b: one function
    "whole-or-split--2x2-product": {"a"},
    # a: split; b: one function
    "whole-or-split--3x3-chained": {"open"},
}


def test_eight_predicted():
    """By every pairing of the 55's counts and both counts of the eight:
    six verdicts forced; `sum-in-composer-or-callee` a tie by one count, and
    by the other its callee's side never the simpler; the split at 3 by 3
    of a rule working on another's result, open."""
    found: dict[str, set[str]] = {pair: set() for pair in PREDICTED}
    for structure, count in COUNTS:
        counts, pairs = cone_of(structure, count)
        for blind in BLIND:
            for pair, margin in margins(blind).items():
                found[pair].add(verdict(counts, pairs, margin))
    assert found == PREDICTED
