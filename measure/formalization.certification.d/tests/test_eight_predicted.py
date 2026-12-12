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
    readings,
)

BLIND = ("held_out.counts.X.tsv", "held_out.counts.Y.tsv")


def margins(blind: str, scorer: str = "held_out.tsv") -> Mapping[str, Counts]:
    """Each pair's seven counts, side a less side b: the scorer's columns
    from `scorer`, the rest from the blind count `blind`."""
    scored: dict[str, dict[str, Counter[str]]] = {}
    with (DATA / scorer).open() as file:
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
    """The readings the cone allows of a pair, side a less side b: `b` where
    a costs clearly more, `a` where b does, and `tie` where they differ by
    less than any difference judged clear (TIE_UNCLEAR)."""
    named = {"above": "b", "tie": "tie", "below": "a"}
    return " or ".join(sorted(named[r] for r in readings(counts, pairs, margin)))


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
    "whole-or-split--3x3-chained": {"a or b or tie"},
}


def test_eight_predicted():
    """By every pairing of the 55's counts and both counts of the eight:
    six verdicts forced, each a difference at least as clear as the least
    judged clear; `sum-in-composer-or-callee` a tie by one count, and by the
    other a tie or its composer's side; the split at 3 by 3 of a rule
    working on another's result, open."""
    found: dict[str, set[str]] = {pair: set() for pair in PREDICTED}
    for structure, count in COUNTS:
        counts, pairs = cone_of(structure, count)
        for blind in BLIND:
            for pair, margin in margins(blind).items():
                found[pair].add(verdict(counts, pairs, margin))
    assert found == PREDICTED


# The owner's verdicts as turned in (`packet/verdicts.md`, 51fcfc5), as a or b
# by `KEY.md`, and the bundle's after discussion (b6225dc).
JUDGED = {
    "bundle-or-split--3-users-need-both": "tie",  # packet 2: "no clear differnce"
    "named-or-bare--1-site": "b",  # packet 6, B, narrowly
    "sum-in-composer-or-callee": "b",  # packet 1, B, plainly
    "whole-or-split--2x2-chained": "a",  # packet 8, B, narrowly
    "whole-or-split--2x2-one-parameter": "b",  # packet 3, A, unclear and slight
    "whole-or-split--2x2-one-record": "a",  # packet 4, A, unclear, slight
    "whole-or-split--2x2-product": "b",  # packet 5, A, narrowly
    "whole-or-split--3x3-chained": "b",  # packet 7, A, narrowly
}


def test_eight_predicted__judged():
    """By every pairing of the 55's counts: the four forced verdicts on
    pairs since judged that are dominated or a named rate are right, the
    product's split and the bundle's split wrong; the sum's forced tie, by the count that finds its
    sides alike, wrong, the owner calling it plainly; the rest open, each
    allowing the owner's verdict."""
    by_mark: dict[str, dict[str, set[str]]] = {
        blind: {"right": set(), "wrong": set(), "open": set()} for blind in BLIND
    }
    for structure, count in COUNTS:
        counts, pairs = cone_of(structure, count)
        for blind in BLIND:
            scored = margins(blind)
            for pair, judged in JUDGED.items():
                found = set(verdict(counts, pairs, scored[pair]).split(" or "))
                right = found == {judged}
                by_mark[blind][
                    "right" if right else "open" if judged in found else "wrong"
                ].add(pair)
    right = {
        "named-or-bare--1-site",
        "whole-or-split--2x2-chained",
        "whole-or-split--2x2-one-parameter",
        "whole-or-split--2x2-one-record",
    }
    assert by_mark == {
        "held_out.counts.X.tsv": {
            "right": right,
            "wrong": {
                "bundle-or-split--3-users-need-both",
                "whole-or-split--2x2-product",
                "sum-in-composer-or-callee",
            },
            "open": {"whole-or-split--3x3-chained"},
        },
        "held_out.counts.Y.tsv": {
            "right": right,
            "wrong": {
                "bundle-or-split--3-users-need-both",
                "whole-or-split--2x2-product",
            },
            "open": {"whole-or-split--3x3-chained", "sum-in-composer-or-callee"},
        },
    }


def test_eight_predicted__twins():
    """The product's whole, judged simpler, and `cut/good-untangled--2x2`'s
    split, judged plainly simpler, differ by the same counts with the sign
    turned, by every count of either: no prices rank both. And by the count
    that finds the sum's sides alike, none rank it."""
    for structure, count in COUNTS:
        untangled = cone_of(structure, count)[0]["cut/good-untangled--2x2"]
        for blind in BLIND:
            product = margins(blind)["whole-or-split--2x2-product"]
            assert {f: -n for f, n in product.items()} == untangled
    alike = {f: 0 for f in sorted(SEVEN)}
    assert margins(BLIND[0])["sum-in-composer-or-callee"] == alike
    assert margins(BLIND[1])["sum-in-composer-or-callee"] != alike
