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
FOUR = frozenset({"agreement", "case", "choice", "traced"})
LETTERS = "re-represent/bad-names-as-letters"
DISPATCH = "re-represent/bad-dispatch-by-name"
UNTOLD_COUNTS = ("untold.tsv", "untold.2.tsv")


def seven(
    count: str = "untold.tsv", features: Collection[str] = SEVEN
) -> Mapping[str, Counts]:
    """`margins`, in the foundation's terms: the scorer's parts, paths and
    names, the blind count of copies, jobs and choices, and one blind count of
    the untold facts; kept to `features`."""
    with (DATA / "structure.tsv").open() as file:
        structure = {row["pair"]: row for row in csv.DictReader(file, delimiter="\t")}
    facts = untold(count)
    result: dict[str, Counts] = {}
    for pair, sides in judged().items():
        found = {"before": Counter[str](), "after": Counter[str]()}
        for side, counted in found.items():
            for column, feature in FROM_SCORER.items():
                counted[feature] += sides[side][column]
            for column, feature in FROM_STRUCTURE.items():
                counted[feature] += int(structure[pair][f"{column}_{side}"])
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


def test_seven_admit():
    """The foundation's seven counts rank what the scorer's columns and the
    untold count rank: every pair but the one that differs in nothing
    counted."""
    counts = seven()
    assert ranked(counts) == counts.keys() - {LETTERS}


def test_four_suffice():
    """Four of the seven rank the same 42, and no three of those four do."""
    counts = seven()
    assert ranked(seven(features=FOUR)) == ranked(counts)
    for dropped in FOUR:
        assert ranked(seven(features=FOUR - {dropped})) != ranked(counts), dropped


def test_judge_forces():
    """What every price in the cone of the pairs satisfies, by either count
    of the untold facts."""
    for count in UNTOLD_COUNTS:
        counts = seven(count)
        pairs = ranked(counts)
        assert pairs is not None, count
        found = partial(standing, counts, pairs)

        for feature in FOUR:
            assert found({feature: 1}) == "forced", (count, feature)
        assert found({"use": 1}) == "contradicted", count
        for feature in ("part", "bundle"):
            assert found({feature: 1}) == "permitted", (count, feature)
            assert found({feature: -1}) == "contradicted", (count, feature)
        assert found({"case": 1, "agreement": -1}) == "forced", count
        assert found({"traced": 1, "agreement": -1}) == "forced", count
        for form in ({"bundle": 1, "part": -1}, {"part": 1, "bundle": -1}):
            assert found(form) == "permitted", (count, form)


def test_judge_forces__one_tie():
    """The price of a use is 0 by one pair alone, judged equal, whose sides
    differ only in two names."""
    counts = seven()
    tie = "equal/method-or-function"
    assert {f: n for f, n in counts[tie].items() if n} == {"use": -2}
    pairs = ranked(counts)
    assert pairs is not None
    assert standing(counts, pairs - {tie}, {"use": 1}) == "permitted"


def test_seven_pairs_bound():
    """Seven pairs locate the region, by either count: the other pairs force
    none of the seven, and the seven alone force each pair of the rest that
    was judged unequal. Those judged equal differ in nothing counted."""
    for count in UNTOLD_COUNTS:
        counts = seven(count)
        pairs = ranked(counts)
        assert pairs is not None, count
        bounding: set[str] = set()
        for pair in pairs:
            others = pairs - {pair}
            if verdict(pair):
                free = standing(counts, others, counts[pair]) != "forced"
            else:
                minus = {f: -n for f, n in counts[pair].items()}
                free = "permitted" in (
                    standing(counts, others, counts[pair]),
                    standing(counts, others, minus),
                )
            if free:
                bounding.add(pair)
        assert bounding == {
            "degrees/bad-localized-with-flags",
            "degrees/good-restated-to-checked",
            "drop-or-defer/defer-good-combined-flags",
            "equal/method-or-function",
            "lift-or-lower/lift-bad-stripping",
            "lift-or-lower/lift-good-units",
            "re-represent/bad-branches-as-arithmetic",
        }, count
        for pair in pairs - bounding:
            if verdict(pair):
                assert standing(counts, bounding, counts[pair]) == "forced", pair
            else:
                assert not any(counts[pair].values()), pair


def test_untold_counts():
    """Two blind counts by one rule: 33 of the 43 pairs counted alike on both
    sides, and 42 with the same side holding more. On the one left the second
    count finds nothing, and no prices then rank it."""
    first, second = (untold(count) for count in UNTOLD_COUNTS)
    assert sum(first[pair] == second[pair] for pair in first) == 33

    def more(sides: tuple[int, int]) -> int:
        return (sides[0] > sides[1]) - (sides[0] < sides[1])

    assert {p for p in first if more(first[p]) != more(second[p])} == {DISPATCH}
    assert second[DISPATCH] == (0, 0)
    counts = seven(UNTOLD_COUNTS[1])
    assert ranked(counts) == counts.keys() - {LETTERS, DISPATCH}
