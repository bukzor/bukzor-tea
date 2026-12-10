"""PRICE_CONE: each judged pair of designs as a linear inequality on the prices
of what is counted in them, read from the scorer's own counts.

A pair is `moves/<move>/<name>/{before,after}/rows.json`, a row per part. Its
name says which side the judge called simpler: `good` the after, `bad` the
before, and under `equal/` neither.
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
    snapshot_judged.py writes from the scorer's rows at a named revision."""
    result: dict[str, dict[str, Counter[str]]] = {}
    with (DATA / "judged.tsv").open() as file:
        for row in csv.DictReader(file, delimiter="\t"):
            sides = result.setdefault(row["pair"], {})
            sides.setdefault(row["side"], Counter())[row["feature"]] = int(row["count"])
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
    unequal scores lower on its simpler side and every pair judged equal
    scores the same. Prices scale freely, so the least margin is 1."""
    features = sorted({f for margin in margins.values() for f in margin})
    price = {f: z3.Real(f) for f in features}
    solver = z3.Solver()
    solver.add(*(p >= 0 for p in price.values()))
    for pair in pairs:
        scored = weighed(price, margins[pair])
        solver.add(scored >= 1 if verdict(pair) else scored == 0)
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
    """Seven pairs are ranked by no prices on what the scorer counts."""
    assert unrankable_alone(margins(with_untold=False)) == {
        "degrees/bad-localized-constant-restated",
        "drop-or-defer/drop-bad-annotations",
        "fold/bad-unrelated-into-one",
        "re-represent/bad-branches-as-arithmetic",
        "re-represent/bad-functions-as-lambdas",
        "re-represent/bad-names-as-letters",
        "re-represent/bad-record-as-dict",
    }


def test_blind_alone__jointly():
    """Nor do the other 36 admit prices together."""
    counts = margins(with_untold=False)
    rest = counts.keys() - unrankable_alone(counts)
    assert len(rest) == 36, len(rest)
    assert admissible(counts, rest) is None


def test_untold_admits():
    """With the untold facts priced, one pair is unrankable alone, and the
    other 42 admit prices together, which are checked against each pair."""
    counts = margins(with_untold=True)
    alone = unrankable_alone(counts)
    assert alone == {"re-represent/bad-names-as-letters"}, alone
    rest = counts.keys() - alone
    prices = admissible(counts, rest)
    assert prices is not None
    assert all(price >= 0 for price in prices.values()), prices
    for pair in rest:
        scored = sum(prices[f] * count for f, count in counts[pair].items())
        assert (scored >= 1) if verdict(pair) else (scored == 0), (pair, scored)


type Standing = Literal["forced", "permitted", "contradicted"]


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
THREE = frozenset({"agreement", "case", "traced"})
FOUR = THREE | {"choice"}
LETTERS = "re-represent/bad-names-as-letters"
DISPATCH = "re-represent/bad-dispatch-by-name"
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
    """The pairs some one price vector ranks as judged: all but those
    unrankable alone; or None where those others admit no prices together."""
    rest = margins.keys() - unrankable_alone(margins)
    return set(rest) if admissible(margins, rest) is not None else None


def cone_of(structure: str, count: str) -> tuple[Mapping[str, Counts], set[str]]:
    """The seven counts by one pair of blind counts, and the pairs ranked."""
    counts = seven(structure, count)
    pairs = ranked(counts)
    assert pairs is not None, (structure, count)
    return counts, pairs


def test_seven_admit():
    """The foundation's seven counts rank what the scorer's columns and the
    untold count rank, by every count: each pair but the one that differs in
    nothing counted, and by the second untold count the one it empties."""
    for structure, count in COUNTS:
        counts, pairs = cone_of(structure, count)
        unranked = {LETTERS, DISPATCH} if count == UNTOLD_COUNTS[1] else {LETTERS}
        assert pairs == counts.keys() - unranked, (structure, count)


def test_three_needed():
    """By every count the seven rank nothing more than agreement, case,
    choice and traced do, and nothing as much without any one of agreement,
    case and traced. Choice is needed by the first count of structure alone."""
    for structure, count in COUNTS:
        _, pairs = cone_of(structure, count)
        assert ranked(seven(structure, count, FOUR)) == pairs, (structure, count)
        for dropped in THREE:
            fewer = ranked(seven(structure, count, SEVEN - {dropped}))
            assert fewer != pairs, (structure, count, dropped)
        three = ranked(seven(structure, count, THREE)) == pairs
        assert three == (structure == STRUCTURE_COUNTS[1]), (structure, count)


def test_judge_forces():
    """What every price in the cone of the pairs satisfies, by every count."""
    for structure, count in COUNTS:
        counts, pairs = cone_of(structure, count)
        found = partial(standing, counts, pairs)
        for feature in THREE:
            assert found({feature: 1}) == "forced", (structure, count, feature)
        assert found({"use": 1}) == "contradicted", (structure, count)
        for feature in ("part", "bundle"):
            assert found({feature: 1}) == "permitted", (structure, count, feature)
        for form in ({"bundle": 1, "part": -1}, {"part": 1, "bundle": -1}):
            assert found(form) == "permitted", (structure, count, form)
        choice = "forced" if structure == STRUCTURE_COUNTS[0] else "permitted"
        assert found({"choice": 1}) == choice, (structure, count)


def test_judge_forces__one_tie():
    """The price of a use is 0 by one pair alone, judged equal, whose sides
    differ only in two names."""
    tie = "equal/method-or-function"
    for structure, count in COUNTS:
        counts, pairs = cone_of(structure, count)
        assert {f: n for f, n in counts[tie].items() if n} == {"use": -2}
        assert standing(counts, pairs - {tie}, {"use": 1}) == "permitted"


def forces(counts: Mapping[str, Counts], kept: Collection[str], pair: str) -> bool:
    """Whether every price in the cone of `kept` ranks `pair` as judged."""
    if verdict(pair):
        return standing(counts, kept, counts[pair]) == "forced"
    else:
        minus = {f: -n for f, n in counts[pair].items()}
        return "permitted" not in (
            standing(counts, kept, counts[pair]),
            standing(counts, kept, minus),
        )


def test_few_pairs_bound():
    """By every count a few pairs locate the region, forcing every other:
    seven by the first count of structure, nine by the second, found by
    leaving out in turn each pair the rest force. Five are forced by no
    others, by every count."""
    always: set[str] | None = None
    for structure, count in COUNTS:
        counts, pairs = cone_of(structure, count)
        alone = {pair for pair in pairs if not forces(counts, pairs - {pair}, pair)}
        few = set(pairs)
        for pair in sorted(pairs):
            if forces(counts, few - {pair}, pair):
                few.discard(pair)
        assert alone <= few, (structure, count)
        assert all(forces(counts, few, pair) for pair in pairs - few)
        assert len(few) == (7, 9)[STRUCTURE_COUNTS.index(structure)], (structure, count)
        always = alone if always is None else always & alone
    assert always == {
        "degrees/bad-localized-with-flags",
        "degrees/good-restated-to-checked",
        "equal/method-or-function",
        "lift-or-lower/lift-bad-stripping",
        "re-represent/bad-branches-as-arithmetic",
    }


def more(sides: tuple[int, int]) -> int:
    """1 where the before holds more, -1 the after, 0 neither."""
    return (sides[0] > sides[1]) - (sides[0] < sides[1])


def test_untold_counts():
    """Two blind counts by one rule: 33 of the 43 pairs counted alike on both
    sides, and 42 with the same side holding more. On the one left the second
    count finds nothing."""
    first, second = (untold(count) for count in UNTOLD_COUNTS)
    assert sum(first[pair] == second[pair] for pair in first) == 33
    assert {p for p in first if more(first[p]) != more(second[p])} == {DISPATCH}
    assert second[DISPATCH] == (0, 0)


def test_structure_counts():
    """Two blind counts by one rule. Of the 43 pairs: jobs alike on all;
    choices alike on 42, and the same side holding more on all; copies alike
    on 38, and the same side holding more on 39."""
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
        ("jobs", 43, 43),
        ("choices", 42, 43),
        ("copies", 38, 39),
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


def test_thresholds_open():
    """By every count the pairs leave each threshold open, the move lowering
    the score at some price in the cone and raising it at another; and of
    one price against a multiple of another, to 8 times, they force a single
    order, a case under two facts traced."""
    kinds = sorted(SEVEN - {"use"})
    always: set[tuple[int, str, str]] | None = None
    for structure, count in COUNTS:
        counts, pairs = cone_of(structure, count)
        found = partial(standing, counts, pairs)
        for name, form in THRESHOLDS.items():
            against = {f: -n for f, n in form.items()}
            assert found(form) == found(against) == "permitted", (count, name)
        ordered = {
            (n, a, b)
            for a, b in product(kinds, repeat=2)
            for n in (1, 2, 4, 8)
            if a != b and found({a: n, b: -1}) == "forced"
        }
        always = ordered if always is None else always & ordered
    assert always == {(n, "traced", "case") for n in (2, 4, 8)}


def test_thresholds_open__few_trade():
    """Why: a pair bounds one price by another only where its sides trade,
    one holding more of one kind and the other more of another. The use
    aside, which is miscounted, 7 to 9 of the pairs ranked do."""
    kinds = SEVEN - {"use"}
    trading: list[int] = []
    for structure, count in COUNTS:
        counts, pairs = cone_of(structure, count)
        trading.append(
            sum(
                any(counts[pair][f] < 0 for f in kinds)
                and any(counts[pair][f] > 0 for f in kinds)
                for pair in pairs
            )
        )
    assert trading == [9, 8, 8, 7]
