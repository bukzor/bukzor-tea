"""READS_2: READS amended (`reads.rule.md`, frozen at ad6e6bc), counted
blind on the 71 judged pairs by two counters (`reads2.tsv`,
`reads2.2.tsv`). Every agreement here is admitted: the amendment was
written after these verdicts.
"""

import csv
from collections.abc import Mapping

from .test_reads import judged
from .test_reads_1 import JUDGED as SIX
from .test_price_cone import DATA
from .test_unseen_callers import KNOWN

COUNTERS = ("reads2.tsv", "reads2.2.tsv")
WIDTHS = (1, 2, 3)


def reads(counter: str) -> Mapping[str, Mapping[str, int]]:
    found: dict[str, dict[str, int]] = {}
    with (DATA / counter).open() as file:
        for row in csv.DictReader(file, delimiter="\t"):
            found.setdefault(row["pair"], {})[row["side"]] = int(row["reads"])
    return found


def first(pair: str) -> str:
    """The owner's or the judges' first verdict: the simpler side, or `tie`."""
    where, _, name = pair.partition("/")
    return SIX[name] if where == "reads-1" else judged(pair)


def says(sides: Mapping[str, int], width: int) -> str:
    (one, a), (other, b) = sorted(sides.items())
    return "tie" if abs(a - b) < width else one if a < b else other


def right(counter: str, width: int) -> int:
    return sum(
        says(sides, width) == first(pair)
        for pair, sides in reads(counter).items()
        if first(pair) != "depends"
    )


def test_reads_2__tie_width():
    """By the rule fixed before the recount was scored, 1."""
    totals = {w: sum(right(c, w) for c in COUNTERS) for w in WIDTHS}
    assert totals == {1: 108, 2: 102, 3: 100}
    assert max(totals, key=lambda w: (totals[w], -w)) == 1


def test_reads_2():
    """Of the 22 the owner judged first (the twelve, the eight, the two),
    both counters give the same verdict on every one; it agrees with the
    owner on 11. It goes against all six wholes judged simpler of the
    eight and the two, and against the three-user bundle's tie."""
    owners = {
        p
        for p in reads(COUNTERS[0])
        if p in KNOWN or p.startswith(("held-out/", "premise-test/"))
    }
    assert len(owners) == 22
    verdicts = {c: {p: says(reads(c)[p], 1) for p in owners} for c in COUNTERS}
    assert verdicts[COUNTERS[0]] == verdicts[COUNTERS[1]]
    found = verdicts[COUNTERS[0]]
    assert sum(found[p] == first(p) for p in owners) == 11
    wholes = {
        "held-out/whole-or-split--2x2-chained",
        "held-out/whole-or-split--2x2-one-parameter",
        "held-out/whole-or-split--2x2-one-record",
        "held-out/whole-or-split--2x2-product",
        "held-out/whole-or-split--3x3-chained",
        "premise-test/whole-or-split--2x2-sum--whole-codebase",
    }
    assert all(found[p] not in (first(p), "tie") for p in wholes)
