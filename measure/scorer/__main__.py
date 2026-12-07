"""The commands: `score DIR`, `compare OLD NEW`, `calibrate [PAIRS]`.

A tree is a directory, or `REV:PATH` read from git (see `trees.read_tree`).
"""

import sys
from collections.abc import Iterable, Iterator, Sequence
from pathlib import Path

from .calibrate import Judgment, judge, tally
from .columns import Row
from .compare import Comparison, compare, heaviest
from .pairs import PAIRS_FILE, load_pairs
from .score import score
from .trees import read_tree

USAGE = """\
usage: python -m scorer score TREE
       python -m scorer compare OLD NEW
       python -m scorer calibrate [PAIRS]"""


def main(argv: Sequence[str]) -> None:
    cwd = Path.cwd()
    match argv:
        case ["score", tree]:
            lines = format_score(_score(tree, cwd))
        case ["compare", old, new]:
            lines = format_comparison(compare(_score(old, cwd), _score(new, cwd)))
        case ["calibrate", *pairs] if len(pairs) <= 1:
            file = Path(pairs[0]) if pairs else PAIRS_FILE
            lines = format_calibration(
                [
                    judge(
                        pair,
                        _score(f"{pair.before}:{pair.path}", cwd),
                        _score(f"{pair.after}:{pair.path}", cwd),
                    )
                    for pair in load_pairs(file)
                ]
            )
        case _:
            sys.exit(USAGE)
    for line in lines:
        print(line)


def _score(spec: str, cwd: Path) -> list[Row]:
    package, sources = read_tree(spec, cwd)
    return score(package, sources)


def format_score(rows: Iterable[Row]) -> Iterator[str]:
    """A row per part, heaviest first, each column shown; then the summary."""
    rows = sorted(rows, key=lambda row: (-row.score, row.qualname))
    names = list(rows[0].columns) if rows else []
    yield "  ".join(["score", *names, "part"])
    for row in rows:
        cells = [_cell(row.score, "score"), *(_cell(row.columns[n], n) for n in names)]
        yield "  ".join([*cells, row.qualname])
    yield f"parts={len(rows)} total={sum(r.score for r in rows)} {_top(rows)}"


def format_comparison(result: Comparison) -> Iterator[str]:
    """Each changed part, largest change first; the totals; the heaviest parts;
    and the flag, if raised."""
    yield "  ".join(["  old", "  new", "delta", "part"])
    for change in result.changes:
        old, new = (_blank(change.old), _blank(change.new))
        yield f"{old:>5}  {new:>5}  {change.delta:+5}  {change.qualname}"
    delta = result.new_total - result.old_total
    yield f"total {result.old_total} -> {result.new_total} ({delta:+})"
    yield f"{_top([result.old_heaviest])} -> {_top([result.new_heaviest])}"
    if result.shifted:
        yield "FLAG: score moved between parts; the heaviest part is no lighter"


def format_calibration(judgments: Sequence[Judgment]) -> Iterator[str]:
    """Per pair, each measure at both revisions, `+` where it ranks the pair
    in the owner's direction; then, per measure, the pairs it ranks rightly."""
    for judgment in judgments:
        pair = judgment.pair
        yield f"{pair.id}  (simpler: {pair.simpler})"
        for name, right in judgment.right.items():
            before, after = judgment.before[name], judgment.after[name]
            yield f"  {'+' if right else '-'} {name:>12}  {before:6} -> {after:6}"
    yield f"rightly ranked, of {len(judgments)} pairs:"
    for name, count in tally(judgments).items():
        yield f"  {name:>12}  {count}"


def _cell(value: int, name: str) -> str:
    return f"{value:>{len(name)}}"


def _blank(score: int | None) -> str:
    return "" if score is None else str(score)


def _top(rows: Iterable[Row | None]) -> str:
    top = heaviest(row for row in rows if row is not None)
    return "heaviest=none" if top is None else f"heaviest={top.score} {top.qualname}"


if __name__ == "__main__":
    main(sys.argv[1:])
