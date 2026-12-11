"""HELD_OUT: the twelve pairs built at thresholds and judged by the owner
after the theory THREE_QUANTITIES had committed its verdicts on them, now
among the 55 and counted blind as the 43 were.
"""

from collections.abc import Collection

import z3

from .test_price_cone import (
    COUNTS,
    NEEDS_BOTH,
    SEVEN,
    UNCLEAR,
    UNTANGLED,
    cone_of,
    ranked,
    seven,
    standing,
    unrankable_alone,
    verdict,
    weighed,
)

THREE = frozenset({"case", "use", "choice", "traced"})  # a choice priced as a use


def test_held_out__unclear_ties():
    """Held as ties, differing by less than any pair judged clear, the two
    pairs the owner called unclear ties empty the cone by both pairings of
    the first structure count, and `special-or-general--2-rules` is in
    every conflict that does."""
    empty = 0
    for structure, count in COUNTS:
        counts = seven(structure, count)
        price = {f: z3.Real(f) for f in sorted(SEVEN)}
        solver = z3.Solver()
        solver.add(*(p >= 0 for p in price.values()))
        for pair in sorted(counts.keys() - unrankable_alone(counts)):
            scored = weighed(price, counts[pair])
            tied = z3.And(scored > -1, scored < 1)
            solver.assert_and_track(scored >= 1 if verdict(pair) else tied, pair)
        if solver.check() == z3.unsat:
            empty += 1
            core = {str(name) for name in solver.unsat_core()}
            assert "equal/special-or-general--2-rules" in core, (structure, count)
            assert core & UNCLEAR, core
    assert empty == 2


def test_three_refuted():
    """No prices on a case, a use, a choice and a fact traced rank what the
    seven rank, by any count; with a price on a bundle they do."""
    for structure, count in COUNTS:
        _, pairs = cone_of(structure, count)

        def ranks(features: Collection[str]) -> bool:
            return ranked(seven(structure, count, features)) == pairs

        assert not ranks(THREE), (structure, count)
        assert ranks(THREE | {"bundle"}), (structure, count)


def test_bundle_forced():
    """By every count a bundle costs more than two parts, two uses and a
    case: the 2 by 2 split's own inequality, and the most the pairs force of
    that form. Held out, the two untangled splits are permitted by the rest,
    which force a bundle above a part and a use; the cut a user needing both
    halves crosses is forced by the rest."""
    bound = {"bundle": 1, "part": -2, "use": -2, "case": -1}
    for structure, count in COUNTS:
        counts, pairs = cone_of(structure, count)
        assert standing(counts, pairs, bound) == "forced", (structure, count)
        for more in ("part", "use", "case"):
            above = {**bound, more: bound[more] - 1}
            assert standing(counts, pairs, above) == "permitted", (structure, more)
        assert UNTANGLED | {NEEDS_BOTH} <= pairs, (structure, count)
        rest = pairs - UNTANGLED
        for pair in UNTANGLED:
            assert standing(counts, rest, counts[pair]) == "permitted", pair
        waist = {"bundle": 1, "part": -1, "use": -1}
        assert standing(counts, rest, waist) == "forced", (structure, count)
        alone = pairs - {NEEDS_BOTH}
        assert standing(counts, alone, counts[NEEDS_BOTH]) == "forced", structure
