"""The scorer's total per side of each pair, and each twin's rows against its pair's, names aside.

    python3 check.py
"""

import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
PACKET = HERE.parent
EXAMPLES = PACKET.parent.parent / "test" / "examples"

TWINS = {
    "bundle-or-split--3-users-need-both--library": "held-out/bundle-or-split--3-users-need-both",
    "named-or-bare--1-site--library": "held-out/named-or-bare--1-site",
}


def rows(case: Path) -> list[dict]:
    return json.loads((case / "rows.json").read_text())


def shape(case: Path) -> Counter[str]:
    """Each row's score, columns and kinds of untold fact, as a multiset: qualnames and lines dropped."""
    return Counter(
        json.dumps(
            [
                r["score"],
                r["columns"],
                len(r["names"]),
                sorted(u.split(": ", 1)[1] for u in r["untold"]),
            ],
            sort_keys=True,
        )
        for r in rows(case)
    )


def main() -> None:
    for pair in sorted(p for p in PACKET.iterdir() if (p / "premise.md").exists()):
        totals = {side: sum(r["score"] for r in rows(pair / side)) for side in "ab"}
        print(f"{pair.name}\ta={totals['a']}\tb={totals['b']}")
    for pair, twin in TWINS.items():
        ours = sorted([shape(PACKET / pair / s) for s in "ab"], key=str)
        theirs = sorted([shape(EXAMPLES / twin / s) for s in "ab"], key=str)
        print(f"twin {pair}: {'same' if ours == theirs else 'DIFFERS'}")


if __name__ == "__main__":
    main()
