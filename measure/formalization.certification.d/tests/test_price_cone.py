"""PRICE_CONE: each judged pair of designs as a linear inequality on the prices
of what is counted in them, read from the scorer's own counts.

A pair is `moves/<move>/<name>/{before,after}/rows.json`, a row per part. Its
name says which side the judge called simpler: `good` the after, `bad` the
before, and under `equal/` neither. Two of those the owner called ties as
unclear, and a cone leaves them out (UNCLEAR).
"""

import csv
import re
from collections import Counter
from collections.abc import Collection, Mapping
from fractions import Fraction
from functools import partial
from itertools import product
from pathlib import Path
from typing import Literal

import z3

DATA = Path(__file__).parents[1]

type Counts = Mapping[str, int]


def judged() -> Mapping[str, Mapping[str, Counter[str]]]:
    """For each pair, each side's features: judged.tsv, which
    snapshot_judged.py writes from the scorer's rows at a named revision.
    The scorer's own count of untold facts is left out: the cone prices the
    blind counts in its place."""
    result: dict[str, dict[str, Counter[str]]] = {}
    with (DATA / "judged.tsv").open() as file:
        for row in csv.DictReader(file, delimiter="\t"):
            sides = result.setdefault(row["pair"], {})
            counts = sides.setdefault(row["side"], Counter())
            if row["feature"] != "untold":
                counts[row["feature"]] = int(row["count"])
    return result


def untold(count: str = "untold.tsv") -> Mapping[str, tuple[int, int]]:
    """Each pair's untold facts, before and after, by one blind count."""
    with (DATA / count).open() as file:
        return {
            row["pair"]: (int(row["before"]), int(row["after"]))
            for row in csv.DictReader(file, delimiter="\t")
        }


def verdict(pair: str) -> int:
    """1 where the after was judged simpler, -1 the before, 0 neither."""
    move, name = pair.split("/")
    if move == "equal":
        return 0
    else:
        found = re.search(r"(?:^|-)(good|bad)-", name)
        assert found, pair
        return 1 if found.group(1) == "good" else -1


def margins(with_untold: bool) -> Mapping[str, Counts]:
    """For each pair, each feature's count in the side judged less simple,
    less its count in the other; for a pair judged equal, before less after."""
    facts = untold()
    result: dict[str, Counts] = {}
    for pair, sides in judged().items():
        b, a = Counter(sides["before"]), Counter(sides["after"])
        if with_untold:
            b["untold"], a["untold"] = facts[pair]
        sign = verdict(pair) or 1
        result[pair] = {f: sign * (b[f] - a[f]) for f in b.keys() | a.keys()}
    return result


def unrankable_alone(margins: Mapping[str, Counts]) -> set[str]:
    """The pairs judged unequal in which no feature counts more on the side
    judged less simple: no prices, none negative, rank such a pair."""
    return {
        pair
        for pair, margin in margins.items()
        if verdict(pair) and all(count <= 0 for count in margin.values())
    }


def weighed(price: Mapping[str, z3.ArithRef], counts: Counts) -> z3.ArithRef:
    total: z3.ArithRef = z3.RealVal(0)
    for f, count in counts.items():
        total += price[f] * count
    return total


def cone(
    margins: Mapping[str, Counts], pairs: Collection[str]
) -> tuple[z3.Solver, Mapping[str, z3.ArithRef]]:
    """The prices, none negative, at which every pair of `pairs` judged
    unequal scores lower on its simpler side, and every pair judged a tie
    differs by less than any of those (TIE_UNCLEAR, TIES). Prices scale
    freely, so the least margin judged clear is 1, and a tie is less."""
    features = sorted({f for margin in margins.values() for f in margin})
    price = {f: z3.Real(f) for f in features}
    solver = z3.Solver()
    solver.add(*(p >= 0 for p in price.values()))
    for pair in pairs:
        scored = weighed(price, margins[pair])
        solver.add(scored >= 1 if verdict(pair) else z3.And(scored > -1, scored < 1))
    return solver, price


def admissible(
    margins: Mapping[str, Counts], pairs: Collection[str]
) -> Mapping[str, Fraction] | None:
    """Prices in the cone of `pairs`, or None where it is empty."""
    solver, price = cone(margins, pairs)
    if solver.check() == z3.sat:
        model = solver.model()
        return {
            f: Fraction(str(model.eval(p, model_completion=True)))
            for f, p in price.items()
        }
    else:
        return None


def test_blind_alone():
    """Fifteen pairs are ranked by no prices on what the scorer counts."""
    assert unrankable_alone(margins(with_untold=False)) == {
        "degrees/bad-localized-constant-restated",
        "drop-or-defer/drop-bad-annotations",
        "fold/bad-unrelated-into-one",
        "re-represent/bad-branches-as-arithmetic",
        "re-represent/bad-functions-as-lambdas",
        "re-represent/bad-names-as-letters",
        "re-represent/bad-record-as-dict",
        *UNBUNDLED,
        *UNTANGLED,
        "drop-or-defer/drop-bad-annotation--1-field",
        "drop-or-defer/drop-bad-annotation--2-fields",
        "lift-or-lower/lower-bad-flag--2-of-3",
    }


def test_blind_alone__jointly():
    """Nor do the other 38 the owner called clear admit prices together."""
    counts = margins(with_untold=False)
    rest = counts.keys() - unrankable_alone(counts) - UNCLEAR
    assert len(rest) == 38, len(rest)
    assert admissible(counts, rest) is None


def test_untold_admits():
    """With the untold facts priced, six pairs are unrankable alone, and the
    other 47 admit prices together, which are checked against each pair."""
    counts = margins(with_untold=True)
    alone = unrankable_alone(counts)
    assert alone == {
        LETTERS,
        "cut/good-unbundled--no-user",
        NEEDS_BOTH,
        *UNTANGLED,
        "lift-or-lower/lower-bad-flag--2-of-3",
    }, alone
    rest = counts.keys() - alone - UNCLEAR
    assert len(rest) == 47, len(rest)
    prices = admissible(counts, rest)
    assert prices is not None
    assert all(price >= 0 for price in prices.values()), prices
    for pair in rest:
        scored = sum(prices[f] * count for f, count in counts[pair].items())
        assert (scored >= 1) if verdict(pair) else (abs(scored) < 1), (pair, scored)


type Standing = Literal["forced", "permitted", "contradicted"]


type Reading = Literal["below", "tie", "above"]


def readings(
    margins: Mapping[str, Counts], pairs: Collection[str], form: Counts
) -> frozenset[Reading]:
    """Where `form`, weighed by the prices, can fall at some price in the
    cone of `pairs`: at or below -1, within a tie of 0, or at or above 1."""
    found: set[Reading] = set()
    for reading in ("below", "tie", "above"):
        solver, price = cone(margins, pairs)
        scored = weighed(price, form)
        if reading == "below":
            solver.add(scored <= -1)
        elif reading == "tie":
            solver.add(scored > -1, scored < 1)
        else:
            solver.add(scored >= 1)
        if solver.check() == z3.sat:
            found.add(reading)
    return frozenset(found)


def standing(
    margins: Mapping[str, Counts], pairs: Collection[str], form: Counts
) -> Standing:
    """Of the claim that `form`, weighed by the prices, is above 0: forced
    where it holds at every price in the cone of `pairs`, contradicted where
    at none, and otherwise permitted. The cone must hold some price."""
    fails, price = cone(margins, pairs)
    fails.add(weighed(price, form) <= 0)
    holds, price = cone(margins, pairs)
    holds.add(weighed(price, form) > 0)
    if fails.check() == z3.unsat:
        return "forced"
    else:
        return "contradicted" if holds.check() == z3.unsat else "permitted"


# FOUNDATION's prices that a pair can show, and where each count comes from.
FROM_SCORER = {"parts": "part", "paths": "case", "names": "use", "lookups": "use"}
FROM_STRUCTURE = {"copies": "agreement", "jobs": "bundle", "choices": "choice"}
SEVEN = frozenset({*FROM_SCORER.values(), *FROM_STRUCTURE.values(), "traced"})
FOUR = frozenset({"case", "traced", "bundle", "choice"})
LETTERS = "re-represent/bad-names-as-letters"
DISPATCH = "re-represent/bad-dispatch-by-name"
NEEDS_BOTH = "cut/good-unbundled--user-needs-both"
UNBUNDLED = {
    "cut/good-unbundled--no-user",
    NEEDS_BOTH,
    "cut/good-unbundled--users-need-one",
}
UNTANGLED = {"cut/good-untangled--2x2", "cut/good-untangled--2x3"}
UNCLEAR = {"equal/restated-or-shared--2-users", "equal/special-or-general--2-rules"}
UNTOLD_COUNTS = ("untold.tsv", "untold.2.tsv")
STRUCTURE_COUNTS = ("structure.tsv", "structure.2.tsv")
COUNTS = tuple(product(STRUCTURE_COUNTS, UNTOLD_COUNTS))


def seven(
    structure: str = STRUCTURE_COUNTS[0],
    count: str = UNTOLD_COUNTS[0],
    features: Collection[str] = SEVEN,
) -> Mapping[str, Counts]:
    """`margins`, in the foundation's terms: the scorer's parts, paths and
    names, one blind count of copies, jobs and choices, and one blind count of
    the untold facts; kept to `features`."""
    with (DATA / structure).open() as file:
        counted = {row["pair"]: row for row in csv.DictReader(file, delimiter="\t")}
    facts = untold(count)
    result: dict[str, Counts] = {}
    for pair, sides in judged().items():
        found = {"before": Counter[str](), "after": Counter[str]()}
        for side, total in found.items():
            for column, feature in FROM_SCORER.items():
                total[feature] += sides[side][column]
            for column, feature in FROM_STRUCTURE.items():
                total[feature] += int(counted[pair][f"{column}_{side}"])
        found["before"]["traced"], found["after"]["traced"] = facts[pair]
        sign = verdict(pair) or 1
        b, a = found["before"], found["after"]
        result[pair] = {f: sign * (b[f] - a[f]) for f in sorted(features)}
    return result


def ranked(margins: Mapping[str, Counts]) -> set[str] | None:
    """The pairs some one price vector ranks as judged: all the owner called
    clear but those unrankable alone; or None where those others admit no
    prices together."""
    rest = margins.keys() - unrankable_alone(margins) - UNCLEAR
    return set(rest) if admissible(margins, rest) is not None else None


def cone_of(structure: str, count: str) -> tuple[Mapping[str, Counts], set[str]]:
    """The seven counts by one pair of blind counts, and the pairs ranked."""
    counts = seven(structure, count)
    pairs = ranked(counts)
    assert pairs is not None, (structure, count)
    return counts, pairs


def test_seven_admit():
    """By every count, the foundation's seven counts rank every pair the
    owner called clear but the one that differs in nothing counted; by the
    second untold count, but the pair it empties too."""
    for structure, count in COUNTS:
        counts, pairs = cone_of(structure, count)
        unranked = {LETTERS}
        if count == UNTOLD_COUNTS[1]:
            unranked.add(DISPATCH)
        assert pairs == counts.keys() - unranked - UNCLEAR, (structure, count)


def test_four_needed():
    """By every count: nothing ranks as much without a case, a fact traced,
    a bundle or a choice; the four alone do not; with a use, or with an
    agreement, they rank all that the seven rank. A part is needed by no
    count."""
    for structure, count in COUNTS:
        _, pairs = cone_of(structure, count)

        def ranks(features: Collection[str]) -> bool:
            return ranked(seven(structure, count, features)) == pairs

        for feature in FOUR:
            assert not ranks(SEVEN - {feature}), (structure, count, feature)
        assert ranks(SEVEN - {"part"}), (structure, count)
        assert not ranks(FOUR), (structure, count)
        assert ranks(FOUR | {"use"}) and ranks(FOUR | {"agreement"}), (structure, count)


def test_judge_forces():
    """By every count, every price in the cone of the pairs puts a price on
    a case, a fact traced, a bundle and a choice, and some price in it puts
    none on a part, a use or an agreement."""
    for structure, count in COUNTS:
        counts, pairs = cone_of(structure, count)
        for feature in sorted(SEVEN):
            found = standing(counts, pairs, {feature: 1})
            forced = feature in FOUR
            assert found == ("forced" if forced else "permitted"), (count, feature)


def forces(counts: Mapping[str, Counts], kept: Collection[str], pair: str) -> bool:
    """Whether every price in the cone of `kept` reads `pair` as judged: a
    clear difference on the side judged, or a tie."""
    judged: Reading = "above" if verdict(pair) else "tie"
    return readings(counts, kept, counts[pair]) == frozenset[Reading]({judged})


def test_few_pairs_bound():
    """Nine to fourteen pairs are forced by no others, and eight of them by
    every count, two of those among the twelve."""
    always: set[str] | None = None
    for structure, count in COUNTS:
        counts, pairs = cone_of(structure, count)
        alone = {pair for pair in pairs if not forces(counts, pairs - {pair}, pair)}
        assert 9 <= len(alone) <= 14, (structure, count, alone)
        always = alone if always is None else always & alone
    assert always == {
        "cut/bad-split-by-region",
        "cut/good-untangled--2x2",
        "degrees/bad-localized-with-flags",
        "degrees/good-restated-to-localized--4-users",
        "drop-or-defer/defer-good-combined-flags",
        "lift-or-lower/lift-bad-stripping",
        "lift-or-lower/lower-bad-flag--2-of-3",
        "re-represent/bad-branches-as-arithmetic",
    }


def more(sides: tuple[int, int]) -> int:
    """1 where the before holds more, -1 the after, 0 neither."""
    return (sides[0] > sides[1]) - (sides[0] < sides[1])


def test_untold_counts():
    """Two blind counts by one rule: 44 of the 55 pairs counted alike on both
    sides, and 53 with the same side holding more. On the two left the
    second count finds nothing."""
    first, second = (untold(count) for count in UNTOLD_COUNTS)
    assert sum(first[pair] == second[pair] for pair in first) == 44
    general = "equal/special-or-general--2-rules"
    assert {p for p in first if more(first[p]) != more(second[p])} == {
        DISPATCH,
        general,
    }
    assert second[DISPATCH] == second[general] == (0, 0)


def test_structure_counts():
    """Two blind counts by one rule. Of the 55 pairs: jobs alike on 54, and
    the same side holding more on all; choices alike on 54, and the same side
    holding more on all; copies alike on 47, and the same side holding more
    on 48."""
    first, second = (
        {
            kind: {
                row["pair"]: (int(row[f"{kind}_before"]), int(row[f"{kind}_after"]))
                for row in rows
            }
            for kind in FROM_STRUCTURE
        }
        for rows in (
            list(csv.DictReader((DATA / name).open(), delimiter="\t"))
            for name in STRUCTURE_COUNTS
        )
    )
    for kind, alike, same_side in (
        ("jobs", 54, 55),
        ("choices", 54, 55),
        ("copies", 47, 48),
    ):
        a, b = first[kind], second[kind]
        assert sum(a[pair] == b[pair] for pair in a) == alike, kind
        assert sum(more(a[pair]) == more(b[pair]) for pair in a) == same_side, kind


# FOUNDATION's thresholds at their smallest instances: each form is above 0
# where the move named lowers the score.
THRESHOLDS: Mapping[str, Counts] = {
    "MERGE_BOUND, a cut that no user crosses": {"bundle": 1, "part": -1},
    "BREAK_EVEN, a rule of one case shared by two users": {
        "case": 1,
        "agreement": 1,
        "part": -1,
        "use": -2,
    },
    "CUT_AT_WAIST, a cut one user crosses": {"bundle": 1, "part": -1, "use": -1},
    "LOWER_FLAGGED, a rule two of three users want": {"agreement": 1, "choice": -3},
    "GENERALIZE_THRESHOLD, two special rules made one": {
        "part": 1,
        "case": 1,
        "choice": -2,
    },
    "SPLIT_INSIDE, three cases by three": {"case": 3, "part": -2, "use": -2},
}


def test_thresholds_decided():
    """By every count the pairs decide three thresholds: a merge of parts
    that share nothing raises the score, a cut one user crosses lowers it,
    and lowering a rule two of three users want behind a flag raises it. A
    split of three cases by three inside one concern is open, and so are
    sharing a rule between two users and making two special rules one: the
    thresholds of the two pairs the owner called unclear. Of one price
    against a multiple of another, to 8 times, they force seven orders by
    every count."""
    decided = {
        "MERGE_BOUND, a cut that no user crosses": "forced",
        "CUT_AT_WAIST, a cut one user crosses": "forced",
        "LOWER_FLAGGED, a rule two of three users want": "contradicted",
    }
    kinds = sorted(SEVEN)
    always: set[tuple[int, str, str]] | None = None
    for structure, count in COUNTS:
        counts, pairs = cone_of(structure, count)
        found = partial(standing, counts, pairs)
        for name, form in THRESHOLDS.items():
            expected = decided.get(name, "permitted")
            assert found(form) == expected, (structure, count, name)
            if expected == "permitted":
                against = {f: -n for f, n in form.items()}
                assert found(against) == "permitted", (structure, count, name)
        ordered = {
            (n, a, b)
            for a, b in product(kinds, repeat=2)
            for n in (1, 2, 4, 8)
            if a != b and found({a: n, b: -1}) == "forced"
        }
        always = ordered if always is None else always & ordered
    assert always is not None
    least = {
        (a, b): min(n for n, x, y in always if (x, y) == (a, b)) for _, a, b in always
    }
    assert least == {
        ("bundle", "part"): 1,
        ("bundle", "use"): 1,
        ("bundle", "case"): 1,
        ("case", "use"): 2,
        ("traced", "use"): 1,
        ("traced", "case"): 2,
        ("choice", "agreement"): 4,
    }


def test_most_dominated():
    """Of the pairs ranked and judged unequal, 23 or 24 are dominated, no
    count being higher on the simpler side, and 23 to 25 trade."""
    for structure, count in COUNTS:
        counts, pairs = cone_of(structure, count)
        unequal = [pair for pair in pairs if verdict(pair)]
        dominated = sum(min(counts[pair].values()) >= 0 for pair in unequal)
        assert dominated in (23, 24), (structure, count)
        assert 23 <= len(unequal) - dominated <= 25, (structure, count)
