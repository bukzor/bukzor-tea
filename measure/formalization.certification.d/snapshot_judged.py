"""Write judged.tsv: for each side of each judged pair, what the scorer counts
in it, as committed at the revision given.

    uv run python snapshot_judged.py REVISION > judged.tsv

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


def snapshot(revision: str) -> list[str]:
    top = read_git("rev-parse", "--show-toplevel").strip()
    listed = read_git("-C", top, "ls-tree", "-r", "--name-only", revision, MOVES)
    lines = ["pair\tside\tfeature\tcount"]
    for path in sorted(listed.splitlines()):
        if path.endswith("/rows.json"):
            move, name, side = path.removeprefix(MOVES + "/").split("/")[:3]
            shown = read_git("-C", top, "show", f"{revision}:{path}")
            # The scorer writes this shape; a guard would not narrow `object`.
            rows = cast("list[Row]", json.loads(shown))
            lines += [
                f"{move}/{name}\t{side}\t{feature}\t{count}"
                for feature, count in sorted(counted(rows).items())
            ]
    return lines


def main() -> None:
    (revision,) = sys.argv[1:]
    print("\n".join(snapshot(revision)))


if __name__ == "__main__":
    main()
