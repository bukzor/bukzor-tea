"""PRICE_CONE: each judged pair of designs as a linear inequality on the prices
of what is counted in them, read from the scorer's own counts.

A pair is `moves/<move>/<name>/{before,after}/rows.json`, a row per part. Its
name says which side the judge called simpler: `good` the after, `bad` the
before, and under `equal/` neither.
"""

import csv
import json
import re
from collections import Counter
from collections.abc import Collection, Mapping
from fractions import Fraction
from pathlib import Path
from typing import cast

import z3

MEASURE = Path(__file__).parents[2]
MOVES = MEASURE / "test/examples/moves"
UNTOLD = Path(__file__).parents[1] / "untold.tsv"

type Counts = Mapping[str, int]


type Polynomial = Mapping[str, int]  # a coefficient for each size unit


type Row = Mapping[str, Mapping[str, int | Polynomial]]


def counted(path: Path) -> Counts:
    """A design's features, from its rows.json: its parts, and each column
    summed over them. A column holding a polynomial in size units gives a
    feature per unit."""
    rows = cast(list[Row], json.loads(path.read_text()))
    total = Counter(parts=len(rows))
    for row in rows:
        for column, value in row["columns"].items():
            terms = {"1": value} if isinstance(value, int) else value
            for unit, coefficient in terms.items():
                total[column if unit == "1" else f"{column} {unit}"] += coefficient
    return total


def untold() -> Mapping[str, tuple[int, int]]:
    with UNTOLD.open() as file:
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
    for before in sorted(MOVES.glob("*/*/before")):
        pair = "/".join(before.parts[-3:-1])
        b, a = (
            Counter(counted(before.parent / side / "rows.json"))
            for side in ("before", "after")
        )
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


def admissible(
    margins: Mapping[str, Counts], pairs: Collection[str]
) -> Mapping[str, Fraction] | None:
    """Prices, none negative, at which every pair of `pairs` judged unequal
    scores lower on its simpler side and every pair judged equal scores the
    same; or None where there are none. Prices scale freely, so the least
    margin is 1."""
    features = sorted({f for pair in pairs for f in margins[pair]})
    price = {f: z3.Real(f) for f in features}
    solver = z3.Solver()
    solver.add(*(p >= 0 for p in price.values()))
    for pair in pairs:
        scored = z3.RealVal(0)
        for f, count in margins[pair].items():
            scored += price[f] * count
        solver.add(scored >= 1 if verdict(pair) else scored == 0)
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
