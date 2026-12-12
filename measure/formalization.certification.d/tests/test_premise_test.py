"""PREMISE_TEST: the verdicts on two crossed pairs of
`measure/test/examples/premise-test/`, committed before the owner judges
them. Each is a 2 by 2 whole (side a) or split with a composer (side b): one
adds the two results and is judged as the whole codebase, the other
multiplies them and is judged with unseen callers.

A pair is the scorer's part, case and use (`premise.tsv`, by
`snapshot_judged.py` at 732b5b3) and one of two blind counts by the rules
frozen at 75838a3 (`premise.counts.X.tsv`, `.Y.tsv`, from b82d6ac).
"""

import z3

from .test_eight_predicted import margins, verdict
from .test_price_cone import COUNTS, SEVEN, Counts, cone_of, weighed

PRODUCT = "whole-or-split--2x2-product--unseen-callers"
SUM = "whole-or-split--2x2-sum--whole-codebase"
BLIND = ("premise.counts.X.tsv", "premise.counts.Y.tsv")
HELD_OUT = ("held_out.counts.X.tsv", "held_out.counts.Y.tsv")
JUDGED_WHOLE = "whole-or-split--2x2-product"  # held out, judged whole: b


def by_judged_whole(held_out: str, margin: Counts) -> str:
    """The verdict forced by the held-out product's alone, judged as the
    whole codebase: its split (a) costing at least 1 more than its whole."""
    product = margins(held_out)[JUDGED_WHOLE]
    found: list[str] = []
    for name in ("a", "b", "tie"):
        price = {f: z3.Real(f) for f in sorted(SEVEN)}
        solver = z3.Solver()
        solver.add(*(p >= 0 for p in price.values()))
        solver.add(weighed(price, product) >= 1)
        scored = weighed(price, margin)
        solver.add(
            {
                "a": scored <= -1,
                "b": scored >= 1,
                "tie": z3.And(scored > -1, scored < 1),
            }[name]
        )
        if solver.check() == z3.sat:
            found.append(name)
    return " or ".join(found)


def test_premise_test():
    """By every count, both pairs count as the held-out product's whole and
    split, so the 55's cone, judged with callers, forces each split (b), and
    the held-out product's verdict, judged as the whole codebase, forces each
    whole (a). If the premise parts the verdicts, the product with unseen
    callers goes split and the sum judged whole goes whole; if the join
    parts them, each goes the other way."""
    for blind, held_out in zip(BLIND, HELD_OUT, strict=True):
        found = margins(blind, "premise.tsv")
        twin = {f: -n for f, n in margins(held_out)[JUDGED_WHOLE].items()}
        assert found == {PRODUCT: twin, SUM: twin}
        for structure, count in COUNTS:
            counts, pairs = cone_of(structure, count)
            assert {p: verdict(counts, pairs, m) for p, m in found.items()} == {
                PRODUCT: "b",
                SUM: "b",
            }
        assert {p: by_judged_whole(held_out, m) for p, m in found.items()} == {
            PRODUCT: "a",
            SUM: "a",
        }


# The owner's verdicts as turned in (`packet/verdicts.md`, 062b436), as a or b
# by `KEY.md`.
JUDGED = {
    SUM: "a",  # packet 1, B: "clearly, in view of KISS/Ro3"
    PRODUCT: "b",  # packet 2, A: "plainly"
}


def test_premise_test__judged():
    """The premise's reading is right on both, the join's on neither, and the
    55's cone, pooled with no premise, on the product alone."""
    by_premise = {PRODUCT: "b", SUM: "a"}
    by_join = {PRODUCT: "a", SUM: "b"}
    pooled = {PRODUCT: "b", SUM: "b"}

    def right(predicted: dict[str, str]) -> set[str]:
        return {p for p, v in predicted.items() if JUDGED[p] == v}

    assert right(by_premise) == {PRODUCT, SUM}
    assert right(by_join) == set()
    assert right(pooled) == {PRODUCT}
