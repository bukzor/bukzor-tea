"""HELD_OUT: the twelve pairs built at thresholds and judged by the owner
after the theory THREE_QUANTITIES had committed its verdicts on them, put to
the cone beside the 43.

`unjudged.tsv` holds each side's seven counts and which side the owner
called simpler. Part, case and use are the scorer's parts, paths, and names
with lookups, as for the 43; the rest are counted by hand.
"""

import csv
from collections.abc import Collection, Mapping

import z3

from .test_price_cone import (
    COUNTS,
    DATA,
    SEVEN,
    Counts,
    Standing,
    cone,
    cone_of,
    weighed,
)

THREE = frozenset({"case", "use", "choice", "traced"})  # a choice priced as a use


def held_out() -> Mapping[str, tuple[str, Counts]]:
    """For each pair, the side called simpler (or `tie`, each of which the
    owner called unclear), and each count in side a less that in side b."""
    sides: dict[str, dict[str, dict[str, str]]] = {}
    with (DATA / "unjudged.tsv").open() as file:
        for row in csv.DictReader(file, delimiter="\t"):
            sides.setdefault(row["pair"], {})[row["side"]] = row
    return {
        pair: (
            found["a"]["simpler"],
            {f: int(found["a"][f]) - int(found["b"][f]) for f in sorted(SEVEN)},
        )
        for pair, found in sides.items()
    }


def both(
    structure: str, count: str, ties: bool, features: Collection[str] = SEVEN
) -> tuple[z3.Solver, Mapping[str, z3.ArithRef]]:
    """The cone of the 43 by one pair of blind counts, cut by the twelve:
    the side called simpler scores lower, and with `ties` a pair called a
    tie scores equal. Prices outside `features` are 0."""
    counts, pairs = cone_of(structure, count)
    solver, price = cone(counts, pairs)
    solver.add(*(price[f] == 0 for f in SEVEN - set(features)))
    for simpler, margin in held_out().values():
        a_less_b = weighed(price, margin)
        if simpler == "a":
            solver.add(a_less_b <= -1)
        elif simpler == "b":
            solver.add(a_less_b >= 1)
        elif ties:
            solver.add(a_less_b == 0)
    return solver, price


def standing(structure: str, count: str, ties: bool, form: Counts) -> Standing:
    """As the cone's `standing`, of the cone cut by the twelve."""
    fails, price = both(structure, count, ties)
    fails.add(weighed(price, form) <= 0)
    holds, price = both(structure, count, ties)
    holds.add(weighed(price, form) > 0)
    if fails.check() == z3.unsat:
        return "forced"
    else:
        return "contradicted" if holds.check() == z3.unsat else "permitted"


EVERY = [
    (structure, count, ties) for structure, count in COUNTS for ties in (True, False)
]


def test_three_refuted():
    """No prices on a case, a use, a choice and a fact traced rank the 43
    and the twelve together, by any count, the unclear ties counted or not.
    With a price on a bundle they do where the ties are left out, and with
    one on an agreement besides where they are held equal."""
    for structure, count, ties in EVERY:

        def ranks(*more: str) -> bool:
            found = both(structure, count, ties, THREE | set(more))[0].check()
            return found == z3.sat

        assert not ranks(), (structure, count, ties)
        assert ranks("bundle") == (not ties), (structure, count, ties)
        assert ranks("bundle", "agreement"), (structure, count, ties)


def test_bundle_forced():
    """By every count, the unclear ties counted or not, every price that
    ranks the 55 puts a price on a case, a fact traced and a bundle, and
    leaves a part and a use open; a bundle costs more than two parts, two
    uses and a case together, and a fact traced more than three uses."""
    for every in EVERY:
        for feature in ("case", "traced", "bundle"):
            assert standing(*every, {feature: 1}) == "forced", (every, feature)
        for feature in ("part", "use"):
            assert standing(*every, {feature: 1}) == "permitted", (every, feature)
        cut = {"bundle": 1, "part": -2, "use": -2, "case": -1}
        assert standing(*every, cut) == "forced", every
        assert standing(*every, {"traced": 1, "use": -3}) == "forced", every


def test_bundle_forced__ties():
    """An agreement and a choice are priced above 0 exactly where the two
    pairs the owner called unclear ties are held to score equal."""
    for structure, count, ties in EVERY:
        for feature in ("agreement", "choice"):
            found = standing(structure, count, ties, {feature: 1})
            assert found == ("forced" if ties else "permitted"), (feature, ties)
