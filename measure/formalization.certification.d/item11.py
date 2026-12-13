"""Item 11: the 28 owner verdicts set against the blind classes
(`dominance.rule.md`), by the weight fixed in
`formalization.cost-of-change.plan.md` before this join: equal per change;
n = 0 for a verdict given as the whole codebase; one shared n for the rest.

Reading a costs cell, fixed before the join, the same for every pair: a
number is itself; `a-b` is its midpoint; `N+E` is N (E, the same edit on
both sides, cancels); `N+` is N; `>2` is 3; `eq` is the other side's value
on that row (0 where both are `eq`); a row with `NA` or any other cell is
left out and reported.

Run from this directory: `python item11.py DIR` with DIR holding `key.tsv`
and `out-1/`, `out-2/`, each with `classes.tsv` and `costs.tsv`.
"""

import csv
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tests.test_reads import judged
from tests.test_reads_1 import JUDGED as SIX

WHOLE = {
    "premise-test/whole-or-split--2x2-sum--whole-codebase",
    "reads-1/four-steps-whole-or-split--whole-codebase",
}
COMPOSER = "reads-1/with-or-without-composer--library"
SEARCH = range(0, 51)


def first(pair: str) -> str:
    where, _, name = pair.partition("/")
    return SIX[name] if where == "reads-1" else judged(pair)


def whole(pair: str) -> bool:
    return pair.startswith("held-out/") or pair in WHOLE


def cell(text: str) -> Fraction | None:
    text = text.strip()
    if m := re.fullmatch(r"(\d+(?:\.\d+)?)-(\d+(?:\.\d+)?)", text):
        return (Fraction(m[1]) + Fraction(m[2])) / 2
    if m := re.fullmatch(r"(\d+(?:\.\d+)?)\+E?", text):
        return Fraction(m[1])
    if text == ">2":
        return Fraction(3)
    if re.fullmatch(r"-?\d+(?:\.\d+)?", text):
        return Fraction(text)
    return None


def side(a: str, b: str) -> tuple[Fraction | None, Fraction | None]:
    if a == "eq" and b == "eq":
        return Fraction(0), Fraction(0)
    if a == "eq":
        return cell(b), cell(b)
    if b == "eq":
        return cell(a), cell(a)
    return cell(a), cell(b)


def margins(out: Path) -> tuple[dict[str, tuple[Fraction, Fraction]], list[str]]:
    """Each pair's Δ(n) = A + n·B, side x less side y, and the rows left out."""
    found: dict[str, tuple[Fraction, Fraction]] = {}
    dropped: list[str] = []
    for row in csv.DictReader((out / "costs.tsv").open(), delimiter="\t"):
        pair = row["pair"].zfill(2)
        xr, yr = side(row["x_re"], row["y_re"])
        xl, yl = side(row["x_leak"], row["y_leak"])
        count = cell(row.get("count") or "1")
        a, b = found.get(pair, (Fraction(0), Fraction(0)))
        found[pair] = (a, b)
        if None in (xr, yr, xl, yl, count):
            dropped.append(f"{pair} {row['change']}")
            continue
        assert xr is not None and yr is not None and xl is not None and yl is not None
        assert count is not None
        found[pair] = (a + count * (xr - yr), b + count * (xl - yl))
    return found, dropped


def sign(v: Fraction) -> str:
    return "x" if v < 0 else "y" if v > 0 else "tie"


type Row = tuple[str, str, str, str, str]  # pair, owner, class, said, mark


def marks(root: Path, out: str) -> tuple[int, list[Row], list[str]]:
    """The shared n, each pair's row, and the cost rows left out."""
    key = {
        r["nn"]: r for r in csv.DictReader((root / "key.tsv").open(), delimiter="\t")
    }
    classes = {
        r["pair"].zfill(2): r
        for r in csv.DictReader((root / out / "classes.tsv").open(), delimiter="\t")
    }
    delta, dropped = margins(root / out)
    library: dict[str, set[int]] = {}
    rows: list[Row] = []
    for nn, k in sorted(key.items()):
        pair, owner_side = k["pair"], first(k["pair"])
        owner = {k["x"]: "x", k["y"]: "y"}.get(owner_side, owner_side)
        kind = classes[nn]["class"]
        a, b = delta.get(nn, (Fraction(0), Fraction(0)))
        if pair == COMPOSER:
            ranks = [sign(a + n * b) for n in range(5)]
            with_side = "x" if k["x"] == "b" else "y"
            said = f"by n=0..4: {ranks} (with the composer: {with_side})"
            rows.append((pair, "depends", kind, said, "depends"))
            continue
        if kind.endswith("dominates"):
            said = kind[0]
            mark = "agrees" if owner == said else "CONTRADICTS"
        elif kind == "equal":
            said, mark = "tie", "agrees" if owner == "tie" else "CONTRADICTS"
        elif kind == "different":
            said, mark = "-", "unscored"
        elif whole(pair):
            said = sign(a)
            mark = "ranked" if said == owner else "NOT RANKED at n=0"
        else:
            library[pair] = {n for n in SEARCH if sign(a + n * b) == owner}
            said = f"A={a} B={b}"
            mark = "library"
        rows.append((pair, owner, kind, said, mark))
    best = max(SEARCH, key=lambda n: (sum(n in s for s in library.values()), -n))
    common = set(SEARCH).intersection(*library.values()) if library else set(SEARCH)
    n = min(common) if common else best
    rows = [
        (
            (p, o, c, s, ("ranked" if n in library[p] else "NOT RANKED") + f" at n={n}")
            if m == "library"
            else (p, o, c, s, m)
        )
        for p, o, c, s, m in rows
    ]
    return n, rows, dropped


def main(root: Path) -> None:
    for out in ("out-1", "out-2"):
        n, rows, dropped = marks(root, out)
        print(f"## {out}\n\nrows left out: {dropped or 'none'}\n")
        print(f"shared n for the library trade-offs: {n}\n")
        for row in rows:
            print("| " + " | ".join(row) + " |")
        print()


if __name__ == "__main__":
    main(Path(sys.argv[1]))
