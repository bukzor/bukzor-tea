"""UNSEEN_CALLERS: what a library's unseen callers take without needing,
counted blind by `callers.rule.md` (`callers.tsv`) on the 22 pairs whose
premise is known, and priced as bundled jobs. Every agreement here is
admitted: the rule was written after these verdicts.
"""

import csv
from collections.abc import Iterator, Mapping

import z3

from .test_eight_predicted import JUDGED as EIGHT
from .test_eight_predicted import margins
from .test_premise_test import JUDGED as TWO
from .test_price_cone import COUNTS, DATA, SEVEN, Counts, cone_of, verdict, weighed

SUM = "held-out/sum-in-composer-or-callee"
type Constraint = tuple[str, Counts, bool]  # pair, margin, judged clear


def unseen() -> Mapping[str, Mapping[str, int]]:
    found: dict[str, dict[str, int]] = {}
    with (DATA / "callers.tsv").open() as file:
        for row in csv.DictReader(file, delimiter="\t"):
            found.setdefault(row["pair"], {})[row["side"]] = int(row["unseen"])
    return found


def constraints(
    structure: str, count: str, blind: str, untagged: bool
) -> Iterator[Constraint]:
    """The pairs judged, each with its unseen callers added to its bundled
    jobs, oriented so a clear verdict is at least 1. The 55's ranked pairs
    whose premise is unsaid are kept, as applications, only if `untagged`."""
    callers = unseen()
    counts, ranked = cone_of(structure, count)
    for pair in sorted(ranked):
        margin = dict(counts[pair])
        sides = callers.get(f"moves/{pair}")
        if sides is None and not untagged:
            continue
        if sides is not None:
            sign = verdict(pair) or 1
            margin["bundle"] += sign * (sides["before"] - sides["after"])
        yield pair, margin, bool(verdict(pair))
    for where, judged, scorer, counted in (
        ("held-out", EIGHT, "held_out.tsv", f"held_out.counts.{blind}.tsv"),
        ("premise-test", TWO, "premise.tsv", f"premise.counts.{blind}.tsv"),
    ):
        found = margins(counted, scorer)
        for pair, side in judged.items():
            margin = dict(found[pair])
            sides = callers[f"{where}/{pair}"]
            margin["bundle"] += sides["a"] - sides["b"]
            if side == "a":
                margin = {f: -n for f, n in margin.items()}
            yield f"{where}/{pair}", margin, side != "tie"


def admits(pairs: Iterator[Constraint], leaving: str = "") -> bool:
    price = {f: z3.Real(f) for f in sorted(SEVEN)}
    solver = z3.Solver()
    solver.add(*(p >= 0 for p in price.values()))
    for pair, margin, clear in pairs:
        if pair == leaving:
            continue
        scored = weighed(price, margin)
        solver.add(scored >= 1 if clear else z3.And(scored > -1, scored < 1))
    return solver.check() == z3.sat


def test_unseen_callers():
    """With the pairs of unsaid premise left out, the twelve, the eight and
    the two admit prices together by every count, but for the sum by the
    count that finds its sides alike (GLUE's miss), which no prices rank."""
    for structure, count in COUNTS:
        for blind in "XY":
            assert admits(constraints(structure, count, blind, False), SUM)
            alike = blind == "X"
            assert admits(constraints(structure, count, blind, False)) != alike


def test_unseen_callers__untagged():
    """Counted as applications, the pairs of unsaid premise empty the cone
    by the first structure count, and not by the second."""
    for structure, count in COUNTS:
        for blind in "XY":
            found = admits(constraints(structure, count, blind, True), SUM)
            assert found == (structure == "structure.2.tsv")
