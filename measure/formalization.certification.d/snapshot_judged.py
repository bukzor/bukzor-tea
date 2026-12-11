"""Write judged.tsv: for each side of each judged pair, what the scorer counts
in it, as committed at the revision given; or the same of another directory
of pairs, such as the held-out pairs.

    uv run python snapshot_judged.py REVISION > judged.tsv
    uv run python snapshot_judged.py REVISION measure/test/examples/held-out

A feature is the number of parts, or a column summed over them; a column
holding a polynomial in size units gives a feature per unit.
"""

import json
import subprocess
import sys
from collections import Counter
from typing import cast

MOVES = "measure/test/examples/moves"

type Polynomial = dict[str, int]  # a coefficient for each size unit
type Row = dict[str, dict[str, int | Polynomial]]


def read_git(*args: str) -> str:
    done = subprocess.run(["git", *args], capture_output=True, text=True, check=True)
    return done.stdout


def counted(rows: list[Row]) -> Counter[str]:
    total = Counter(parts=len(rows))
    for row in rows:
        for column, value in row["columns"].items():
            terms = {"1": value} if isinstance(value, int) else value
            for unit, coefficient in terms.items():
                total[column if unit == "1" else f"{column} {unit}"] += coefficient
    return total


def snapshot(revision: str, pairs: str = MOVES) -> list[str]:
    top = read_git("rev-parse", "--show-toplevel").strip()
    listed = read_git("-C", top, "ls-tree", "-r", "--name-only", revision, pairs)
    lines = ["pair\tside\tfeature\tcount"]
    for path in sorted(listed.splitlines()):
        if path.endswith("/rows.json"):
            *pair, side, _ = path.removeprefix(pairs + "/").split("/")
            shown = read_git("-C", top, "show", f"{revision}:{path}")
            # The scorer writes this shape; a guard would not narrow `object`.
            rows = cast("list[Row]", json.loads(shown))
            lines += [
                f"{'/'.join(pair)}\t{side}\t{feature}\t{count}"
                for feature, count in sorted(counted(rows).items())
            ]
    return lines


def main() -> None:
    print("\n".join(snapshot(*sys.argv[1:])))


if __name__ == "__main__":
    main()
