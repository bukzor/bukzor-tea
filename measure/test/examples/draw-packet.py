#!/usr/bin/env python3
"""Draw a blind judging packet from a directory of pairs.

    python3 draw-packet.py DIR

DIR holds one subdirectory per pair, each with `a/pkg/*.py` and
`b/pkg/*.py`, and optionally `premise.md`, the world the pair lives in,
shown under its heading on both sides (absent: the whole codebase). Order and sides come from the system's random source and are
never printed. It writes `DIR/KEY.md` (open only after judging) and
`DIR/packet/`, in the owner's format (2026-12-12): `A.md` and `B.md` for
`vimdiff`, a cover letter `README.md`, and a form `verdicts.md`. It refuses
to overwrite an existing draw.
"""

import secrets
import sys
from pathlib import Path

COVER = """\
# {n} pairs to judge

Each pair is one program written two ways, side A in `A.md` and side B in
`B.md`, under the same `## Pair N` heading:

    vimdiff A.md B.md

Which side is simpler, or is there no clear difference? Then: how clear is
it? A tie means "no clear difference", not "exactly equal". Judge each
pair alone, in the world its heading states. Where it states none, each
side is the whole program: no code outside it refers to it, and it imports
nothing but the standard library. A function nothing in it calls is only
where the program starts.

Write your verdicts in `verdicts.md`. Leave commentary anywhere: in
`verdicts.md` under the pair, or inline in `A.md` or `B.md` beside the line
it is about. The code here is a copy, and editing it changes nothing.

Nothing outside this directory is needed. Files beside it (`KEY.md`, a
README, any predictions) give away the sides or what was predicted: open
them only after you're done.
"""


def side_md(label, rows):
    out = [f"# Side {label}", ""]
    for n, root, side in rows:
        out += [f"## Pair {n}", ""]
        if (root / "premise.md").exists():
            out += ["> " + (root / "premise.md").read_text().strip().replace("\n", "\n> "), ""]
        for m in sorted((root / side / "pkg").glob("*.py")):
            out += [f"`{m.name}`", "", "```python", m.read_text().rstrip("\n"), "```", ""]
    return "\n".join(out).rstrip("\n") + "\n"


def main(root):
    packet = root / "packet"
    if packet.exists() or (root / "KEY.md").exists():
        sys.exit(f"{root} already has a draw")
    rng = secrets.SystemRandom()
    pairs = sorted(p for p in root.iterdir() if (p / "a").is_dir())
    rng.shuffle(pairs)
    draws = []
    for p in pairs:
        sides = ["a", "b"]
        rng.shuffle(sides)
        draws.append((p, *sides))
    packet.mkdir()
    for label, i in (("A", 1), ("B", 2)):
        rows = [(n, d[0], d[i]) for n, d in enumerate(draws, 1)]
        (packet / f"{label}.md").write_text(side_md(label, rows))
    (packet / "README.md").write_text(COVER.format(n=len(draws)))
    form = ["# Verdicts", "", "Verdict: `A`, `B` or `tie`. Clarity: your words (e.g. plainly, narrowly).", ""]
    for n in range(1, len(draws) + 1):
        form += [f"## Pair {n}", "", "- verdict:", "- clarity:", "- notes:", ""]
    (packet / "verdicts.md").write_text("\n".join(form).rstrip("\n") + "\n")
    key = ["# Key to the packet", "", "Open only after judging.", "",
           "| packet | pair | A is | B is |", "| --- | --- | --- | --- |"]
    key += [f"| {n} | `{p.name}` | `{a}/` | `{b}/` |" for n, (p, a, b) in enumerate(draws, 1)]
    (root / "KEY.md").write_text("\n".join(key) + "\n")
    print(f"{len(draws)} pairs drawn")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
