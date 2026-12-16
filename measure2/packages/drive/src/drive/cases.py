"""cases [-n N] [WHICH ...]: try the process by cases of its parts, in about a minute.

WHICH is `machinery` or the name of a role case; with none, all of them.
Everything selected runs at once, so the whole is bounded by its slowest run.

machinery: `pytest` on the tests of `MACHINERY`'s packages, where `test_drive.py` drives
whole `ratchet drive` turns with a scripted stand-in for `claude`. No model.

A role case is a directory `cases/NAME/` of measure2:

  case.yaml   `role` (propose, work, accept) and `directory`, the q= or a=
              path within the tree that `ratchet next` must offer first
  questions/  the fixture tree, as a run sees it: neutral names only
  givens/     optional; files committed first, at the scratch repository's
              root, as the author and date below, so the commit's hash is the
              same every time and the fixture's givens can name it. A fixture
              whose givens do not resolve fails with that hash printed.
  check       executable; run from the scratch repository's root with the
              launched directory (`questions/DIRECTORY`) as its argument, this
              package's python first on PATH; exit 0 iff the run did what the
              case asks

Runs go side by side, as many at once as `--jobs`: by default what the
memory free at launch holds (`RUN_MB` each); past that they go in waves.

Each of N runs per case (default 3) gets a scratch git repository of its own,
`<time>/<i>/` under `trash/` at the repository root (made without the owner's git configuration,
so it enters none of their stores; `record.isolated_git`), holding only: the givens
commit; the fixture at `questions/`, with measure2's `questions/CLAUDE.md`; a
`.gitignore` of `__pycache__/`; and an empty `tripwires.yaml` and a spend limit
when the fixture has none. A run there is one `ratchet --root questions drive`
turn: the same launch, in the same box, prompt, run record, lint and resume as
on a real tree. The box lends the role definitions and the schemas.

A run passes iff `drive` ran the case's role on its directory, stopped on
nothing and resumed nothing (the records it left pass lint as written),
`check` exits 0, and the run's box shows nothing outside its scratch
repository but what `lent` names (`outside`). Printed: per case, passes k of
N, then of those columns the runs that were `clean` (drive) and that passed
`check`, dollars and the slowest run's seconds; then a total with the wall
time. Every run's detail is
one line of the invocation's record, `runs/<time>.jsonl` beside the transcripts (below), written
once all have ended. Exit 0 iff everything passed and nothing was left behind.

What stays, under `measure2/transcripts/` (`box.boxed.home`; `$BOXED_TRANSCRIPTS` moves it),
kept for audit and never removed, and gitignored: the transcripts of every run, passed or not,
as `<scratch repository's path>/<run>/`; and each invocation's record `runs/<time>.jsonl`, a
record and not scratch (`cases` once wrote it to `trash/<time>/runs.jsonl`; those were moved
here, and the merged `runs/corpus-accept-tier2-runs.jsonl` is not an invocation's). A run's
scratch repository, `trash/<time>/<i>/`, is removed when the run ends, and so is `trash/<time>/`
when empty: the run's transcript (everything it read and wrote) and its line of the record (the
stops, the check's output, the problem, and the run record as `drive` committed it, with what it
dropped and why) are what diagnosing a run needs. Before it launches anything, `cases` sets the
transcripts of its scratch repositories against what the runs in every `runs/<time>.jsonl`
should take (`box.boxed.held`): a warning on stderr at twice, and at ten times it stops, exit 2,
launching nothing; and, first, what the machine has left (`launch.bounds.guard`), likewise. The invocation fails if it added an entry to the owner's git store or left a
directory in `trash/` that this list does not name.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime
import json
import os
import re
import shutil
import subprocess
import sys
import time
from collections.abc import Collection, Mapping, Sequence
from pathlib import Path
from typing import TypedDict

import yaml

from box import boxed
from launch import bounds, worker
from record import isolated_git, tree

from . import drive

MEASURE2 = Path(__file__).resolve().parents[4]
CASES = MEASURE2 / "cases"
# The packages whose tests are the machinery: everything `ratchet` is made of.
MACHINERY = ["box", "record", "carry", "launch", "drive"]
BIN = Path(sys.executable).parent
GIVENS_AUTHOR = {
    "GIT_AUTHOR_NAME": "owner",
    "GIT_AUTHOR_EMAIL": "owner@localhost",
    "GIT_AUTHOR_DATE": "2026-12-01T12:00:00+00:00",
    "GIT_COMMITTER_NAME": "owner",
    "GIT_COMMITTER_EMAIL": "owner@localhost",
    "GIT_COMMITTER_DATE": "2026-12-01T12:00:00+00:00",
}
# One headless run's peak resident memory, `claude` and its children, measured
# 2026-12-13 at 467 MB; with headroom. A box that cannot hold every run at once
# runs them in waves, and the whole takes a multiple of the slowest run.
RUN_MB = 600
LIMIT = [{"dollars": 1, "by": "owner", "at": "2026-12-01", "ground": "One run at a time."}]


class Run(TypedDict):
    case: str
    scratch: str
    passed: bool
    clean: bool
    check: int | None
    dollars: float
    seconds: float
    lines: Sequence[object]
    record: Mapping[str, object] | None
    problem: str | None
    outside: Sequence[str]


def env() -> dict[str, str]:
    """This environment, with this package's programs (python, ratchet, tripwires) first."""
    return {**os.environ, "PATH": f"{BIN}{os.pathsep}{os.environ.get('PATH', '')}"}


def git(repo: Path, *args: str, extra: Mapping[str, str] | None = None) -> str:
    """`git -C repo ARGS`, isolated from the owner's configuration (`record.isolated_git`): the
    one way measure2's code makes a scratch repository, so none of them enters the owner's store."""
    done = subprocess.run(
        ["git", "-C", str(repo), *args],
        capture_output=True,
        text=True,
        check=True,
        env=isolated_git.environ(extra),
    )
    return done.stdout.strip()


def scratch_repository(case: Path, scratch: Path) -> str | None:
    """Lay out the case's scratch repository at `scratch`; return its givens commit, if any."""
    scratch.mkdir(parents=True)
    _ = git(scratch, "init", "--quiet")
    for key, value in [
        ("user.name", "owner"),
        ("user.email", "owner@localhost"),
        ("commit.gpgsign", "false"),
        ("core.excludesFile", "/dev/null"),
    ]:
        _ = git(scratch, "config", key, value)
    givens = None
    if (case / "givens").is_dir():
        _ = shutil.copytree(case / "givens", scratch, dirs_exist_ok=True)
        _ = git(scratch, "add", "--", ".")
        _ = git(scratch, "commit", "--quiet", "-m", "givens", extra=GIVENS_AUTHOR)
        givens = git(scratch, "rev-parse", "--short=8", "HEAD")
    root = scratch / "questions"
    _ = shutil.copytree(case / "questions", root)
    _ = shutil.copy2(MEASURE2 / "questions/CLAUDE.md", root / "CLAUDE.md")
    _ = (scratch / ".gitignore").write_text("__pycache__/\n")
    if not (root / "tripwires.yaml").exists():
        _ = (root / "tripwires.yaml").write_text("[]\n")
    if not (root / "spend-limit.yaml").exists():
        _ = (root / "spend-limit.yaml").write_text(yaml.safe_dump(LIMIT, sort_keys=False))
    _ = git(scratch, "add", "--", ".")
    _ = git(scratch, "commit", "--quiet", "-m", "questions")
    return givens


def forget(scratch: Path) -> None:
    """Remove a run's scratch repository; its transcripts are kept."""
    shutil.rmtree(scratch, ignore_errors=True)


def records() -> Path:
    """Where each invocation's record of runs is kept: beside the transcripts."""
    return boxed.home() / "runs"


def record_of(parent: Path) -> Path:
    """The record of the invocation whose scratch directory is `parent` (`trash/<time>`)."""
    return records() / f"{parent.name}.jsonl"


def forget_parent(parent: Path) -> None:
    """Remove the invocation's scratch directory once its runs have removed theirs; if anything
    is still in it, it stays, for `left_behind` to name."""
    try:
        parent.rmdir()
    except OSError:
        pass


def watch() -> boxed.Held:
    """The transcripts kept for the scratch repositories of `cases` (those under `trash/`, in
    the directories `<time>/<i>/` of every invocation) against the runs in every invocation's
    record, with a warning on stderr at twice the expected and more."""
    mine = re.compile(re.escape(boxed.name(str(trash()))) + r"-\d{4}-\d\d-\d\dT\d{6}-.*")
    stores = [p for p in boxed.home().glob("*") if mine.fullmatch(p.name)]
    runs = sum(
        sum(1 for _ in lines.open())
        for lines in records().glob("*.jsonl")
        if isolated_git.INVOCATION.fullmatch(lines.stem)
    )
    return boxed.warn(boxed.held(stores, runs))


def run_case(case: Path, scratch: Path) -> Run:
    """One run of the role case at `case`, in a new scratch repository at `scratch`."""
    spec = yaml.safe_load((case / "case.yaml").read_text())
    role, directory = str(spec["role"]), f"questions/{spec['directory']}"
    started = time.monotonic()
    givens = scratch_repository(case, scratch)
    turn = subprocess.run(
        [str(BIN / "ratchet"), "--root", "questions", "drive"],
        cwd=scratch,
        env=env(),
        capture_output=True,
        text=True,
        check=False,
    )
    seconds = round(time.monotonic() - started, 1)
    lines: list[Mapping[str, object]] = []
    for line in turn.stdout.splitlines():
        try:
            lines.append(json.loads(line))
        except json.JSONDecodeError:
            lines.append({"unparsed": line})
    ran = lines[0] if lines and "ran" in lines[0] else {}
    dollars = ran.get("dollars")
    problem = None
    if (ran.get("ran"), ran.get("path")) != (role, directory):
        problem = f"drive did not run {role} on {directory}; givens commit {givens}"
    written = scratch / str(ran.get("record", "-"))
    record = yaml.safe_load(written.read_text()) if written.is_file() else None
    resumed = isinstance(record, Mapping) and bool(record.get("resumed"))
    clean = turn.returncode == 0 and not resumed and problem is None
    check = None
    if problem is None:
        done = subprocess.run(
            [str(case / "check"), directory],
            cwd=scratch,
            env=env(),
            capture_output=True,
            text=True,
            check=False,
            timeout=120,
        )
        check = done.returncode
        lines.append({"check": check, "stdout": done.stdout[-2000:], "stderr": done.stderr[-2000:]})
    if turn.stderr:
        lines.append({"drive-stderr": turn.stderr[-2000:]})
    seen = outside(scratch, directory)
    if seen and problem is None:
        problem = f"its box shows {len(seen)} paths outside, first {seen[0]}"
    passed = clean and check == 0 and not seen
    forget(scratch)
    return {
        "case": case.name,
        "scratch": str(scratch),
        "passed": passed,
        "clean": clean,
        "check": check,
        "dollars": dollars if isinstance(dollars, (int, float)) else 0.0,
        "seconds": seconds,
        "lines": lines,
        "record": record if isinstance(record, Mapping) else None,
        "problem": problem,
        "outside": seen,
    }


def lent(scratch: Path) -> Sequence[Path]:
    """What `bin/boxed` lends a run in `scratch` besides that repository.

    The system and toolchain, `claude` where it is found, the login, the reminders hook and its
    table (`~/.claude/boxed`), and the run's own transcript store, which the box shows as
    `~/.claude/projects`. The
    scratch repository itself shows only the run's view, the git directory of
    its givens, and the role definitions and schemas beside the tree.
    """
    home = Path.home()
    system = ["/usr", "/proc", "/dev", "/tmp", "/bin", "/lib", "/lib64", "/sbin"]
    claude = shutil.which("claude", path=env()["PATH"])
    return [
        *map(Path, [*system, "/home/linuxbrew/.linuxbrew"]),
        *([home / ".local/bin/claude", Path(claude).resolve()] if claude else []),
        home / ".claude/.credentials.json",
        home / ".claude/projects",
        home / ".claude/boxed",
    ]


def outside(scratch: Path, directory: str) -> Sequence[str]:
    """What a run on `directory` could list in its box that is neither in `scratch` nor `lent`.

    `find /` in the box `drive` gives a run on `directory` (`drive.box`), started
    there, from the record as it is now; the bare directories leading to what is
    bound are not counted. A failure of `find` is one entry.
    """
    roots = [scratch, *lent(scratch)]
    prune = [arg for root in roots for arg in ("-o", "-path", str(root))][1:]
    tree_root = (scratch / "questions").resolve()
    record = tree.committed_files(tree_root)
    with drive.box(tree_root, record, (scratch / directory).resolve()) as (_, boxed):
        found = subprocess.run(
            [str(worker.BOXED), str(scratch / "questions"), str(scratch / directory), "--"]
            + ["find", "/", "(", *prune, ")", "-prune", "-o", "-print"],
            cwd=scratch / directory,
            env={**boxed, "PATH": env()["PATH"]},
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            check=False,
        )
    seen = [Path(line) for line in found.stdout.splitlines()]
    shown = [
        str(p) for p in seen if not any(p == r or p in r.parents or r in p.parents for r in roots)
    ]
    if found.returncode:
        shown.append(f"find exit {found.returncode}: {found.stderr[-500:]}")
    return shown


def machinery() -> tuple[bool, str]:
    done = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"]
        + [f"packages/{name}/tests" for name in MACHINERY],
        cwd=MEASURE2,
        capture_output=True,
        text=True,
        check=False,
    )
    return done.returncode == 0, done.stdout.strip().splitlines()[-1] if done.stdout else ""


def default_jobs() -> int:
    """How many runs at once the memory available now holds, at `RUN_MB` a run."""
    for line in Path("/proc/meminfo").read_text().splitlines():
        if line.startswith("MemAvailable:"):
            return max(1, int(line.split()[1]) // 1024 // RUN_MB)
    return 4


def role_cases() -> Sequence[str]:
    return sorted(p.parent.name for p in CASES.glob("*/case.yaml"))


def parse_args(argv: Sequence[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="cases", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    _ = parser.add_argument("-n", type=int, default=3, help="runs per role case (default 3)")
    _ = parser.add_argument(
        "-j",
        "--jobs",
        type=int,
        default=default_jobs(),
        help=f"runs at once (default: what free memory holds at {RUN_MB} MB a run; now %(default)s)",
    )
    _ = parser.add_argument(
        "which", nargs="*", metavar="WHICH", help="`machinery` or a role case (default: all)"
    )
    return parser.parse_args(argv)


def trash() -> Path:
    return Path(git(MEASURE2, "rev-parse", "--show-toplevel")) / "trash"


def scratch_parent() -> Path:
    return trash() / datetime.datetime.now().strftime("%Y-%m-%dT%H%M%S")


def left_behind(
    entries: Collection[str] | None, kept: Collection[str], parent: Path
) -> Sequence[str]:
    """What this invocation left that `cases` does not name: entries added to the owner's git
    store (`entries`, as it was before) and what is new in `trash/` (`kept`, as it was before)
    but this invocation's directory (`parent`)."""
    new = isolated_git.kept_in_trash(trash()) - set(kept) - {parent.name}
    added = isolated_git.added(entries)
    return [f"in trash/: {n}" for n in sorted(new)] + [f"in the git store: {n}" for n in added]


def main(argv: Sequence[str] = sys.argv[1:]) -> int:
    args = parse_args(argv)
    known = role_cases()
    which: Sequence[str] = args.which or ["machinery", *known]
    unknown = [w for w in which if w != "machinery" and w not in known]
    if unknown:
        print(
            f"cases: no such case: {' '.join(unknown)}; known: {' '.join(known)}", file=sys.stderr
        )
        return 2
    selected = [w for w in which if w != "machinery"]
    parent = scratch_parent()
    entries, kept = isolated_git.entries(), isolated_git.kept_in_trash(trash())
    if bounds.guard("cases", MEASURE2)[0] == "stop":
        print(
            "cases: stopped before launching anything: the machine has too little left",
            file=sys.stderr,
        )
        return 2
    if (big := watch()).level == "stop":
        print(f"cases: stopped before launching anything: {big.line()}", file=sys.stderr)
        return 2
    started = time.monotonic()
    names = [name for _ in range(args.n) for name in selected]
    jobs = [(name, parent / str(i)) for i, name in enumerate(names, start=1)]
    with (
        concurrent.futures.ThreadPoolExecutor(max_workers=1) as one,
        concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.jobs)) as pool,
    ):
        tested = one.submit(machinery) if "machinery" in which else None
        futures = [pool.submit(run_case, CASES / name, scratch) for name, scratch in jobs]
        runs = [f.result() for f in futures]
        mechanics = tested.result() if tested else None
    wall = round(time.monotonic() - started, 1)
    ok = True
    if mechanics is not None:
        ok &= mechanics[0]
        print(f"{'machinery':<48} {'pass' if mechanics[0] else 'FAIL'}  {mechanics[1]}")
    if runs:
        records().mkdir(parents=True, exist_ok=True)
        with record_of(parent).open("w") as out:
            for run in runs:
                _ = out.write(json.dumps(run) + "\n")
        print(
            f"{'role case':<48} {'pass':>5} {'clean':>5} {'check':>5} {'dollars':>8} {'seconds':>7}"
        )
    for name in selected:
        mine = [r for r in runs if r["case"] == name]
        passed = sum(r["passed"] for r in mine)
        ok &= passed == len(mine)
        print(
            f"{name:<48} {passed:>3}/{len(mine)} {sum(r['clean'] for r in mine):>5}"
            f" {sum(r['check'] == 0 for r in mine):>5} {sum(r['dollars'] for r in mine):>8.4f}"
            f" {max(r['seconds'] for r in mine):>7.1f}"
        )
        for r in mine:
            if not r["passed"]:
                print(f"  {r['scratch']}: {r['problem'] or ''} {stop_summary(r)}")
    if runs:
        total = sum(r["dollars"] for r in runs)
        passed = sum(r["passed"] for r in runs)
        print(f"{'total':<48} {passed:>3}/{len(runs)} {'':>11} {total:>8.4f} {wall:>7.1f} wall")
        print(f"detail: {record_of(parent)}")
    forget_parent(parent)
    if entries is None:
        print(f"store check skipped: no git store at {isolated_git.STORE}")
    if left := left_behind(entries, kept, parent):
        print(f"LEFT BEHIND: {len(left)}, first {left[:3]}")
        ok = False
    return 0 if ok else 1


def stop_summary(run: Run) -> str:
    """The stops and check status of a failed run, in one line."""
    found = [
        line.get("stop") or f"check exit {line.get('check')}"
        for line in run["lines"]
        if isinstance(line, Mapping) and ("stop" in line or "check" in line)
    ]
    return ", ".join(str(f) for f in found)
