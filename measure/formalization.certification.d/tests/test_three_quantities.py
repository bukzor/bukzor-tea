"""THREE_QUANTITIES: the candidate theory that a design costs its reader three
things only, the cases it tells apart, the uses between its parts and the
facts it leaves to trace; put to the judged pairs and to FOUNDATION's moves.
"""

from collections.abc import Mapping
from dataclasses import replace
from itertools import product

from .test_foundation import (
    CORE,
    COUNTS as USERS,
    RULE,
    SIZES,
    AnySize,
    Design,
    Prices,
    Sizes,
    generalized,
    layered,
    lower,
    merge,
    pair,
    score,
    specials,
    waisted,
)
from .test_price_cone import (
    COUNTS,
    UNTOLD_COUNTS,
    Counts,
    cone_of,
    forces,
    ranked,
    seven,
    standing,
    untold,
    verdict,
)

QUANTITIES = frozenset({"case", "use", "traced"})
UNRELATED = "fold/bad-unrelated-into-one"


def three(case: int, use: int, traced: int) -> Prices:
    """The theory's prices: nothing else costs."""
    return Prices(
        case=case,
        part=0,
        use=use,
        agreement=0,
        choice=0,
        bundle=0,
        told=0,
        traced=traced,
    )


THREE = [three(*values) for values in product((1, 2), repeat=3)]

type Needs = Mapping[str, frozenset[str]]  # the rules each user needs


def unneeded(design: Design, needs: Needs) -> int:
    """For each use, the concerns of the part used that state nothing the
    user needs."""
    return sum(
        not concern.rules & needs[user]
        for user, part in design.items()
        for name in part.uses
        for concern in design[name].concerns
    )


def theory(prices: Prices, sizes: Sizes, design: Design, needs: Needs) -> int:
    """UNNEEDED_TRACED: the score, and a fact traced by each user for each
    concern it uses and does not need."""
    return score(prices, sizes, design) + prices.traced * unneeded(design, needs)


def test_three_predict():
    """By every count the three quantities rank each pair the seven rank; 29
    of the pairs judged unequal are dominated and 8 or 9 trade; and every
    price that ranks the rest ranks each pair but three, two of them by
    every count."""
    always: set[str] | None = None
    for structure, count in COUNTS:
        _, by_seven = cone_of(structure, count)
        counts = seven(structure, count, QUANTITIES)
        pairs = ranked(counts)
        assert pairs is not None and pairs == by_seven, (structure, count)
        unequal = [pair for pair in pairs if verdict(pair)]
        dominated = sum(min(counts[pair].values()) >= 0 for pair in unequal)
        assert dominated == 29, (structure, count)
        assert len(unequal) - dominated in (8, 9), (structure, count)
        alone = {pair for pair in pairs if not forces(counts, pairs - {pair}, pair)}
        assert len(alone) == 3, (structure, count, alone)
        always = alone if always is None else always & alone
    assert always == {
        "degrees/bad-localized-with-flags",
        "re-represent/bad-branches-as-arithmetic",
    }


def test_three_breaks__no_cut():
    """At the three prices no cut lowers the score, costing a use for each
    user that crosses it, and merging two parts that share nothing is free."""
    for prices, k in product(THREE, USERS):
        for crossing in range(k + 1):
            whole, halves = waisted(k, crossing)
            sizes = AnySize(1)
            found = score(prices, sizes, halves) - score(prices, sizes, whole)
            assert found == crossing * prices.use, (prices, k, crossing)
        apart = pair(1, 1, 0)
        together = merge(apart, "a", "b")
        assert score(prices, AnySize(1), together) == score(prices, AnySize(1), apart)


def test_three_breaks__choices_free():
    """At the three prices a rule that two users want, lowered behind a flag
    into a layer of any number of users, never raises the score; and rules
    made one general rule lower it wherever the cases fall, whatever the
    users then choose."""
    for prices, size in product(THREE, SIZES):
        for k in range(3, 40):
            before = layered(k, 2)
            after = lower(before, RULE, CORE)
            found = score(prices, {RULE: size}, after) - score(
                prices, {RULE: size}, before
            )
            assert found == prices.case * (1 - size), (prices, size, k)
        for k, general in product(USERS, SIZES):
            found = score(prices, {RULE: general}, generalized(k)) - score(
                prices, AnySize(size), specials(k)
            )
            assert found == prices.case * (general - k * size), (prices, k, general)


def needing(k: int, crossing: int) -> Needs:
    """Of `waisted`'s k users, the first `crossing` need both concerns and
    the rest the one the part keeps."""
    return {
        f"user{i}": frozenset({"x", "y"} if i < crossing else {"x"}) for i in range(k)
    }


def test_unneeded_traced():
    """With a fact traced for each concern used and not needed, a cut costs
    a use for each user that crosses it and saves a tracing for each that
    does not."""
    for prices, k in product(THREE, USERS):
        for crossing in range(k + 1):
            whole, halves = waisted(k, crossing)
            needs = needing(k, crossing)
            found = theory(prices, AnySize(1), halves, needs) - theory(
                prices, AnySize(1), whole, needs
            )
            saved = (k - crossing) * prices.traced
            assert found == crossing * prices.use - saved, (prices, k, crossing)


def test_unneeded_traced__judge_decides():
    """Every price in the cone of the judged pairs has such a cut lower the
    score, by every count, exactly where at most half the users cross it;
    and by every count none has it lower the score where all do."""
    cones = [cone_of(structure, count) for structure, count in COUNTS]
    for k in range(1, 6):
        for crossing in range(k + 1):
            form = {"traced": k - crossing, "use": -crossing}
            found = {standing(counts, pairs, form) for counts, pairs in cones}
            assert (found == {"forced"}) == (2 * crossing <= k), (k, crossing, found)
            assert (found == {"contradicted"}) == (crossing == k), (k, crossing)


def test_unneeded_traced__listed():
    """The one judged pair that bundles: two parts that share nothing made
    one, each of its two users passing an argument it has no use for and
    discarding a result. Both blind counts find four facts untold there and
    none before, two for each user; and it is ranked by those alone, a part
    fewer and a job more being all else that differs."""
    for count in UNTOLD_COUNTS:
        assert untold(count)[UNRELATED] == (0, 4), count
    for structure, count in COUNTS:
        margin = {f: n for f, n in seven(structure, count)[UNRELATED].items() if n}
        assert margin == {"bundle": 1, "part": -1, "traced": 4}, (structure, count)


def chosen(structure: str, count: str) -> Mapping[str, Counts]:
    """The three quantities of each pair, a choice counted as a use."""
    return {
        pair: {
            "case": margin["case"],
            "traced": margin["traced"],
            "use": margin["use"] + margin["choice"],
        }
        for pair, margin in seven(structure, count).items()
    }


def test_choice_is_use():
    """With a choice priced as a use, a rule that `wanting` of k users want,
    lowered behind a flag, pays a case and a use in every user against the
    copies saved, so two of enough users is a loss; and k rules made one
    general rule pay a use in each user against the cases saved."""
    for prices, size, k in product(THREE, SIZES, range(3, 12)):
        prices = replace(prices, choice=prices.use)
        for wanting in range(1, k):
            before = layered(k, wanting)
            found = score(prices, {RULE: size}, lower(before, RULE, CORE)) - score(
                prices, {RULE: size}, before
            )
            saved = (wanting - 1) * prices.case * size
            assert found == prices.case + k * prices.use - saved, (prices, k, wanting)
        for general in SIZES:
            found = score(prices, {RULE: general}, generalized(k)) - score(
                prices, AnySize(size), specials(k)
            )
            saved = prices.case * (k * size - general)
            assert found == k * prices.use - saved, (prices, k, general)


def test_choice_is_use__judged():
    """By every count the three quantities, a choice counted among the
    uses, rank every pair the seven rank, and with one pair held out the
    rest force it for all but three."""
    for structure, count in COUNTS:
        _, by_seven = cone_of(structure, count)
        counts = chosen(structure, count)
        pairs = ranked(counts)
        assert pairs is not None and pairs == by_seven, (structure, count)
        alone = {pair for pair in pairs if not forces(counts, pairs - {pair}, pair)}
        assert len(alone) == 3, (structure, count, alone)


def test_choice_is_use__two_ratios():
    """What the theory leaves open is two ratios. By every count the pairs
    force a fact traced above a use and a use below two cases, and leave
    open a use against one case. So three cases by three entangled, split,
    lowers the score at every price in the cone, 3 cases saved against 2
    uses, where at seven prices it was open; and the moves that turn on a
    use against a case stay open, each at its smallest instance lowering
    the score at some price in the cone and raising it at another."""
    turning = {
        "a rule of one case shared by two users": {"case": 1, "use": -2},
        "a rule of two cases shared by two users": {"case": 2, "use": -2},
        "a rule of two cases that two of three users want, lowered": {
            "case": 1,
            "use": -3,
        },
        "two rules of two cases made one of three": {"case": 1, "use": -2},
        "two cases by three, split": {"case": 1, "use": -2},
    }
    for structure, count in COUNTS:
        counts = chosen(structure, count)
        pairs = ranked(counts)
        assert pairs is not None
        assert standing(counts, pairs, {"traced": 1, "use": -1}) == "forced"
        assert standing(counts, pairs, {"case": 2, "use": -1}) == "forced"
        assert standing(counts, pairs, {"case": 3, "use": -2}) == "forced"
        for name, form in turning.items():
            against = {f: -n for f, n in form.items()}
            found = standing(counts, pairs, form), standing(counts, pairs, against)
            assert found == ("permitted", "permitted"), (count, name, found)
