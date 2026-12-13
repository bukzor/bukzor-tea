"""UNSEEN_CALLERS: what a library's unseen callers take without needing,
counted blind by `callers.rule.md` as frozen at d5b0906 (`callers.tsv`,
`callers.2.tsv`, two counters) on all 65 judged pairs, and priced as
bundled jobs. Every agreement or failure here is admitted: the rule was
written after these verdicts.
"""

import csv
from collections.abc import Iterator, Mapping
from pathlib import Path

import z3

from .test_eight_predicted import JUDGED as EIGHT
from .test_eight_predicted import margins
from .test_premise_test import JUDGED as TWO
from .test_price_cone import COUNTS, DATA, SEVEN, Counts, cone_of, verdict, weighed

SUM = "held-out/sum-in-composer-or-callee"
COUNTERS = ("callers.tsv", "callers.2.tsv")
EXAMPLES = Path(__file__).parents[2] / "test" / "examples"
LIBRARY = "This module is one part of a larger codebase"


def stated(premise: Path) -> bool:
    """Stated before the freeze: the eight's and the two's, and the twelve's,
    the only libraries among the 55; the 43's were filed after it."""
    pair = premise.parent.relative_to(EXAMPLES)
    return pair.parts[0] != "moves" or premise.read_text().startswith(LIBRARY)


KNOWN = {
    str(p.parent.relative_to(EXAMPLES))
    for where in ("moves", "held-out", "premise-test")
    for p in (EXAMPLES / where).glob("**/premise.md")
    if stated(p)
}
type Constraint = tuple[str, Counts, bool]  # pair, margin, judged clear


def unseen(counter: str) -> Mapping[str, Mapping[str, int]]:
    found: dict[str, dict[str, int]] = {}
    with (DATA / counter).open() as file:
        for row in csv.DictReader(file, delimiter="\t"):
            found.setdefault(row["pair"], {})[row["side"]] = int(row["unseen"])
    return found


def constraints(
    counter: str, structure: str, count: str, blind: str, only_known: bool
) -> Iterator[Constraint]:
    """The pairs judged, the sum aside, each with its unseen callers added
    to its bundled jobs, oriented so a clear verdict is at least 1; the
    55's kept only where their premise is stated, if `only_known`."""
    callers = unseen(counter)
    counts, ranked = cone_of(structure, count)
    for pair in sorted(ranked):
        if only_known and f"moves/{pair}" not in KNOWN:
            continue
        sides = callers[f"moves/{pair}"]
        margin = dict(counts[pair])
        sign = verdict(pair) or 1
        margin["bundle"] += sign * (sides["before"] - sides["after"])
        yield pair, margin, bool(verdict(pair))
    for where, judged, scorer, counted in (
        ("held-out", EIGHT, "held_out.tsv", f"held_out.counts.{blind}.tsv"),
        ("premise-test", TWO, "premise.tsv", f"premise.counts.{blind}.tsv"),
    ):
        found = margins(counted, scorer)
        for pair, side in judged.items():
            if f"{where}/{pair}" == SUM:
                continue
            margin = dict(found[pair])
            sides = callers[f"{where}/{pair}"]
            margin["bundle"] += sides["a"] - sides["b"]
            if side == "a":
                margin = {f: -n for f, n in margin.items()}
            yield f"{where}/{pair}", margin, side != "tie"


def admits(pairs: Iterator[Constraint]) -> bool:
    price = {f: z3.Real(f) for f in sorted(SEVEN)}
    solver = z3.Solver()
    solver.add(*(p >= 0 for p in price.values()))
    for _, margin, clear in pairs:
        scored = weighed(price, margin)
        solver.add(scored >= 1 if clear else z3.And(scored > -1, scored < 1))
    return solver.check() == z3.sat


def test_unseen_callers():
    """As frozen, by both counters and every count, no prices rank even the
    22 pairs of stated premise, nor all 65: the rule lets a caller skip a
    job wherever an argument makes it change nothing, and both counters
    read that of plain data, which halves the count on the 2 by 2 wholes."""
    assert len(KNOWN) == 22
    for counter in COUNTERS:
        for structure, count in COUNTS:
            for blind in "XY":
                for only_known in (True, False):
                    found = constraints(counter, structure, count, blind, only_known)
                    assert not admits(found)


def test_unseen_callers__halved():
    """The 2 by 2 wholes of the premise's twins, counted 2 in the trial
    before the skip clause, are counted 1 by the frozen rule."""
    for counter in COUNTERS:
        callers = unseen(counter)
        assert callers["moves/cut/good-untangled--2x2"]["before"] == 1
        assert (
            callers["premise-test/whole-or-split--2x2-product--unseen-callers"]["a"]
            == 1
        )
