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
    STRUCTURE_COUNTS,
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
    """Held to score equal, the two pairs the owner called unclear ties
    empty the cone by three of the four pairings of counts, and
    `special-or-general--2-rules` is in every conflict that does."""
    empty = 0
    for structure, count in COUNTS:
        counts = seven(structure, count)
        price = {f: z3.Real(f) for f in sorted(SEVEN)}
        solver = z3.Solver()
        solver.add(*(p >= 0 for p in price.values()))
        for pair in sorted(counts.keys() - unrankable_alone(counts)):
            scored = weighed(price, counts[pair])
            solver.assert_and_track(scored >= 1 if verdict(pair) else scored == 0, pair)
        if solver.check() == z3.unsat:
            empty += 1
            core = {str(name) for name in solver.unsat_core()}
            assert "equal/special-or-general--2-rules" in core, (structure, count)
            assert core & UNCLEAR, core
    assert empty == 3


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
    """By every count, a bundle costs more than a part; by the first
    structure count, more than a part and two uses; by the second, more than
    a part and one use is left open. The whole-or-split pairs at 2 by 2 and 2 by 3
    are ranked by no count, and the cut a user needing both halves crosses
    is ranked by the first structure count only."""
    for structure, count in COUNTS:
        counts, pairs = cone_of(structure, count)
        assert standing(counts, pairs, {"bundle": 1, "part": -1}) == "forced"
        wider = standing(counts, pairs, {"bundle": 1, "part": -1, "use": -2})
        narrow = standing(counts, pairs, {"bundle": 1, "part": -1, "use": -1})
        first = structure == STRUCTURE_COUNTS[0]
        assert wider == ("forced" if first else "permitted"), (structure, count)
        assert narrow == ("forced" if first else "permitted"), (structure, count)
        assert not pairs & UNTANGLED
        assert (NEEDS_BOTH in pairs) == first, (structure, count)
