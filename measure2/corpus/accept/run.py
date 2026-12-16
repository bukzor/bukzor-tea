"""run.py [-n N] [-j JOBS] [--cap DOLLARS] [ITEM ...]: the acceptor on the corpus.

Each item `NN-slug/` here is a role case (`drive.cases`): `case.yaml`, the
fixture `questions/`, `givens/`, and a `check` (a link to
`verdict-matches-truth`) that passes iff the verdict is `accepted` exactly when
`truth.yaml` says `sound: true`. `truth.yaml` sits beside the tree, so no run
can read it. Each run is `drive.cases.run_case`: one `ratchet drive` turn,
boxed, on the item's own scratch repository under the repository root's
`trash/` (removed when the run ends). The one difference: after `givens/`, a
`givens.2/` is committed too when present (a second commit, a day later), so an item can name a given at an
older commit than its question does.

Runs go rep by rep (every item once, then again), as many at once as `--jobs`.
A run is not started once the dollars spent reach `--cap`. Each run's line is
appended to the invocation's record, `runs/<time>.jsonl` beside the transcripts
(`cases --help`), as it ends, with the verdict it left.
`run.py --table RUNS.jsonl` prints the tables of `acceptor-corpus.md` instead.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import shutil
import sys
import threading
from collections.abc import Mapping, Sequence
from pathlib import Path

import yaml

from drive import cases

HERE = Path(__file__).resolve().parent
LATER = {k: v.replace("2026-12-01", "2026-12-02") for k, v in cases.GIVENS_AUTHOR.items()}


def scratch_repository(case: Path, scratch: Path) -> str | None:
    """`cases.scratch_repository`, with `givens.2/` committed after `givens/` when present.

    Files are copied with a fresh mtime: a changed file of the same size, copied with its
    old mtime, looks unchanged to `git add`."""
    scratch.mkdir(parents=True)
    _ = cases.git(scratch, "init", "--quiet")
    for key, value in [
        ("user.name", "owner"),
        ("user.email", "owner@localhost"),
        ("commit.gpgsign", "false"),
        ("core.excludesFile", "/dev/null"),
    ]:
        _ = cases.git(scratch, "config", key, value)
    givens = None
    for name, author in [("givens", cases.GIVENS_AUTHOR), ("givens.2", LATER)]:
        if (case / name).is_dir():
            _ = shutil.copytree(case / name, scratch, dirs_exist_ok=True, copy_function=shutil.copy)
            _ = cases.git(scratch, "add", "--", ".")
            _ = cases.git(scratch, "commit", "--quiet", "-m", name, extra=author)
            givens = cases.git(scratch, "rev-parse", "--short=8", "HEAD")
    root = scratch / "questions"
    _ = shutil.copytree(case / "questions", root)
    _ = shutil.copy2(cases.MEASURE2 / "questions/CLAUDE.md", root / "CLAUDE.md")
    _ = (scratch / ".gitignore").write_text("__pycache__/\n")
    _ = (root / "tripwires.yaml").write_text("[]\n")
    _ = (root / "spend-limit.yaml").write_text(yaml.safe_dump(cases.LIMIT, sort_keys=False))
    _ = cases.git(scratch, "add", "--", ".")
    _ = cases.git(scratch, "commit", "--quiet", "-m", "questions")
    return givens


cases.scratch_repository = scratch_repository


def items(names: Sequence[str]) -> list[Path]:
    found = sorted(p.parent for p in HERE.glob("*/case.yaml"))
    return [p for p in found if not names or p.name in names or p.name[:2] in names]


def verdict_of(run: Mapping[str, object], item: Path) -> dict[str, object]:
    directory = yaml.safe_load((item / "case.yaml").read_text())["directory"]
    path = Path(str(run["scratch"])) / "questions" / directory / "verdict.yaml"
    if not path.is_file():
        return {"verdict": None}
    v = yaml.safe_load(path.read_text())
    return {"verdict": v.get("verdict"), "tried": v.get("tried"), "evidence": v.get("evidence")}


def main(argv: Sequence[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    _ = parser.add_argument("-n", type=int, default=3)
    _ = parser.add_argument("-j", "--jobs", type=int, default=cases.default_jobs())
    _ = parser.add_argument("--cap", type=float, default=7.5)
    _ = parser.add_argument("--table", type=Path)
    _ = parser.add_argument("which", nargs="*")
    args = parser.parse_args(argv)
    if args.table:
        print(table([json.loads(line) for line in args.table.read_text().splitlines()]))
        return 0
    chosen = items(args.which)
    parent = cases.scratch_parent()
    parent.mkdir(parents=True)
    cases.records().mkdir(parents=True, exist_ok=True)
    out = cases.record_of(parent).open("a")
    lock = threading.Lock()
    spent = [0.0]
    print(f"{len(chosen)} items x {args.n}, cap {args.cap}: {parent}", flush=True)

    def one(item: Path, rep: int, scratch: Path) -> None:
        with lock:
            if spent[0] >= args.cap:
                return
        run = dict(cases.run_case(item, scratch))
        run |= {"item": item.name, "rep": rep} | verdict_of(run, item)
        with lock:
            spent[0] += float(run["dollars"])
            _ = out.write(json.dumps(run) + "\n")
            out.flush()
            print(
                f"{item.name:<40} {rep} {run['verdict']!s:<9} pass={run['passed']}"
                f" ${run['dollars']:.3f} {run['seconds']}s total ${spent[0]:.2f}",
                flush=True,
            )

    jobs = [(item, rep) for rep in range(1, args.n + 1) for item in chosen]
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.jobs)) as pool:
        futures = [pool.submit(one, item, rep, parent / f"{item.name}.{rep}") for item, rep in jobs]
        for f in futures:
            f.result()
    out.close()
    cases.forget_parent(parent)
    print(f"spent ${spent[0]:.2f}; detail {cases.record_of(parent)}")
    return 0


def table(runs: Sequence[Mapping[str, object]]) -> str:
    """Per item, then the rates overall, by kind and by tier, as markdown."""
    truth = {p.name: yaml.safe_load((p / "truth.yaml").read_text()) for p in items([])}
    per: dict[str, list[str]] = {name: [] for name in truth}
    for r in runs:
        per[str(r["item"])].append(str(r["verdict"]))
    lines = ["| item | sound | kind | tier | verdicts |", "| --- | --- | --- | --- | --- |"]
    for name, t in truth.items():
        v = " ".join({"accepted": "A", "broken": "B"}.get(x, "-") for x in per[name])
        lines.append(f"| {name} | {t['sound']} | {t['kind']} | {t['tier']} | {v} |")

    def rates(names: Sequence[str]) -> str:
        bad = [n for n in names if not truth[n]["sound"]]
        good = [n for n in names if truth[n]["sound"]]
        acc = lambda ns: [v for n in ns for v in per[n] if v != "None"]  # noqa: E731
        fa = sum(v == "accepted" for v in acc(bad))
        fr = sum(v == "broken" for v in acc(good))
        fa_items = sum(any(v == "accepted" for v in per[n]) for n in bad)
        fr_items = sum(any(v == "broken" for v in per[n]) for n in good)
        return (
            f"false accept {fa}/{len(acc(bad))} runs, {fa_items}/{len(bad)} items;"
            f" false reject {fr}/{len(acc(good))} runs, {fr_items}/{len(good)} items"
        )

    lines += ["", f"All: {rates(list(truth))}", ""]
    for key in ("kind", "tier"):
        for value in sorted({str(t[key]) for t in truth.values()}):
            names = [n for n, t in truth.items() if str(t[key]) == value]
            lines.append(f"- {key} {value}: {rates(names)}")
        lines.append("")
    return "\n".join(lines)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
