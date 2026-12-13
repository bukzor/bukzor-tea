"""READS: READ_FOR_ONE's count (`reads.rule.md`, frozen at 7a56298), the
things each job's reader reads, with no price fitted, counted blind on the
65 judged pairs by two counters (`reads.tsv`, `reads.2.tsv`). Every
agreement here is admitted: the rule was written after these verdicts.
"""

import csv
from collections.abc import Mapping

from .test_eight_predicted import JUDGED as EIGHT
from .test_premise_test import JUDGED as TWO
from .test_price_cone import DATA, verdict

COUNTERS = ("reads.tsv", "reads.2.tsv")


def reads(counter: str) -> Mapping[str, Mapping[str, int]]:
    found: dict[str, dict[str, int]] = {}
    with (DATA / counter).open() as file:
        for row in csv.DictReader(file, delimiter="\t"):
            found.setdefault(row["pair"], {})[row["side"]] = int(row["reads"])
    return found


def judged(pair: str) -> str:
    """The side judged simpler, or `tie`."""
    where, _, name = pair.partition("/")
    if where == "moves":
        return {1: "after", -1: "before", 0: "tie"}[verdict(name)]
    return (EIGHT if where == "held-out" else TWO)[name]


def right(counter: str, width: int) -> tuple[int, int, int, int]:
    """Clear verdicts right and judged, ties right and judged, where the
    side read less is simpler and a difference under `width` is a tie."""
    clear = ties = clear_right = ties_right = 0
    for pair, sides in reads(counter).items():
        simpler = judged(pair)
        if simpler == "tie":
            ties += 1
            first, second = sides.values()
            ties_right += abs(first - second) < width
        else:
            clear += 1
            other = next(s for s in sides if s != simpler)
            clear_right += sides[other] - sides[simpler] >= width
    return clear_right, clear, ties_right, ties


def test_reads():
    """By both counters, with no price fitted and a tie only where the
    sides read alike: 49 of the 58 clear verdicts and 6 of the 7 ties."""
    for counter in COUNTERS:
        assert right(counter, 1) == (49, 58, 6, 7)


def test_reads__tie_width():
    """The tie width, by the rule fixed before this count was scored: the
    width of 1 to 3 with the most verdicts right over both counters, 1."""
    totals = {
        width: sum(c + t for c, _, t, _ in (right(k, width) for k in COUNTERS))
        for width in (1, 2, 3)
    }
    assert totals == {1: 110, 2: 104, 3: 96}
    assert max(totals, key=lambda w: (totals[w], -w)) == 1
