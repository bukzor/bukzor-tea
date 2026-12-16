"""unit DIR --model M --minutes N --usd X [--hide PATH ...] [--apply PATCH ...]
         [--keep-changes PATHSPEC ...] [--resume]

Launch one headless worker on a unit of a sitting's work, boxed, bounded and billed, and keep
what it leaves in DIR. DIR is the unit's directory in measure2 and holds `brief.md`.

The worker is `claude -p --agent unit` (`.claude/agents/unit.md`: it may change anything it
can see; only DIR is kept; its job is `brief.md`; it writes `report.md`), started in DIR with
the prompt `Begin.`, in `bin/boxed` with `BOXED_OVERLAY`: measure2 at its real path, writable
over a memory layer that ends with the box, DIR bound through from the host, the repository's
history read-only. It has no sub-agent tool. Its bounds are the table's (`launch/bounds.yaml`):
told N minutes, reminded by the hook as they pass, ended at twice N (`stop`); capped at X
dollars by `--max-budget-usd`. Before anything is launched the machine guard reads what the
filesystem has left (`launch.bounds.guard`) and refuses below its levels.

  --hide PATH       shown to the worker as an empty directory or file (a plan, earlier attacks,
                    `../.git` for no history); each --apply PATCH inside measure2 is hidden too
  --apply PATCH     applied to the layer before the worker starts, unseen by it (planted defects)
  --keep-changes    what the worker changed outside DIR is kept only under these paths (from
                    measure2): see below
  --resume          continue the same worker: its session, with DIR/message.md as the message

Before the launch, `brief.md` (and for --resume `message.md`) is committed if it is not
already as it is. After the worker ends: a `brief.md` it changed is put back; what it changed
outside DIR is `DIR/changes.patch`, made in the box at its end (`inbox.sh`), nothing asked of
the worker; if every path it touches is under a --keep-changes PATHSPEC, it is applied to the
working tree and the suite is run (`SUITE`): passing, those paths are committed with DIR;
failing, the patch is taken back out and left in DIR with why. Otherwise it is refused whole
and left in DIR. Then DIR is committed (not pushed), by its paths only.

Printed: one JSON line: `ended` (done, error, time, cost, refused), `minutes`, `dollars`,
`kept` (DIR's files committed), `changes` (none, applied, refused, failed, with `why`),
`commit`, `session`, `record`. The run record, one JSON line per launch of the worker, is kept
beside its transcripts: `transcripts/<measure2>/unit-<DIR>.jsonl` (`box.boxed.home`). Exit 0 iff
the worker ended `done` and nothing was refused.

[!DRAFT] agent-authored 2026-12-16, unit 030 of the trust plan, vetoable.
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
import re
import subprocess
import sys
import time
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path

from box import boxed
from record import git
from record.tree import Json

from . import bounds, worker

MEASURE2 = boxed.MEASURE2
INBOX = Path(__file__).with_name("inbox.sh")
# How long after the kill the box may take to snapshot what the worker changed.
SLACK_SECONDS = 120
# The suite a kept change must pass before it is committed; a test puts a stand-in here.
SUITE = [sys.executable, "-m", "pytest", "packages", "-q", "-p", "no:cacheprovider"]
SUITE_SECONDS = 290
AGENT = "unit"


@dataclass(frozen=True)
class Unit:
    """A unit: its directory, and the tree (measure2) and repository it is in."""

    dir: Path
    tree: Path
    top: Path

    @property
    def rel(self) -> str:
        """DIR from the repository's top, as git names it."""
        return str(self.dir.relative_to(self.top))

    @property
    def run(self) -> str:
        """The run's name, the same for every launch of the unit, so a resume finds its store."""
        return "unit-" + boxed.name(str(self.dir.relative_to(self.tree)))

    @property
    def store(self) -> Path:
        return boxed.transcripts(self.tree, self.run)

    @property
    def record(self) -> Path:
        return self.store.with_name(self.store.name + ".jsonl")


def parse_args(argv: Sequence[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="unit", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    _ = parser.add_argument("dir", metavar="DIR", type=Path)
    _ = parser.add_argument("--model", required=True)
    _ = parser.add_argument("--minutes", type=float, required=True)
    _ = parser.add_argument("--usd", type=float, required=True)
    _ = parser.add_argument("--hide", nargs="+", default=[], type=Path, metavar="PATH")
    _ = parser.add_argument("--apply", nargs="+", default=[], type=Path, metavar="PATCH")
    _ = parser.add_argument("--keep-changes", nargs="+", default=[], metavar="PATHSPEC")
    _ = parser.add_argument("--resume", action="store_true")
    return parser.parse_args(argv)


def now() -> datetime.datetime:
    return datetime.datetime.now().astimezone().replace(microsecond=0)


def git_run(top: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", "-C", str(top), *args],
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        check=False,
    )


def commit_paths(top: Path, paths: Sequence[str], message: str) -> str | None:
    """Commit `paths` (from `top`) as they are in the working tree, by name only: the new commit,
    or None if there was nothing to commit. Ignored files stay out."""
    _ = git_run(top, "add", "-A", "--", *paths)
    if git_run(top, "diff", "--cached", "--quiet", "--", *paths).returncode == 0:
        return None
    done = git_run(top, "commit", "-q", "-m", message, "--", *paths)
    if done.returncode != 0:
        raise RuntimeError(f"git commit failed: {done.stderr}")
    return git_run(top, "rev-parse", "HEAD").stdout.strip()


def last_session(unit: Unit) -> str | None:
    """The session of the unit's last launch, from its run record."""
    if not unit.record.exists():
        return None
    lines = [json.loads(x) for x in unit.record.read_text().splitlines() if x.strip()]
    sessions = [x.get("session") for x in lines if x.get("session")]
    return str(sessions[-1]) if sessions else None


def touched(patch: str) -> list[str]:
    """The paths (from the repository's top) a `git diff` touches, both sides of a rename."""
    found: list[str] = []
    for line in patch.splitlines():
        if m := re.match(r"diff --git a/(.+) b/(.+)$", line):
            for path in m.groups():
                if path not in found:
                    found.append(path)
    return found


def theirs(top: Path, patch: str) -> str:
    """`patch` less the files the working tree already holds as the patch leaves them.

    The worker's layer lies over the live tree, so a file the worker never wrote shows the host's
    edits made while it ran, and the box's diff counts them as the worker's. Those files are
    already as the patch would leave them; a file the worker did write is not, unless both wrote
    the same thing, when dropping it changes nothing."""
    kept: list[str] = []
    for section in re.split(r"(?m)^(?=diff --git )", patch):
        if not section.startswith("diff --git "):
            continue
        there = subprocess.run(
            ["git", "-C", str(top), "apply", "-R", "--check", "--binary", "-"],
            input=section,
            capture_output=True,
            text=True,
            check=False,
        )
        if there.returncode != 0:
            kept.append(section)
    return "".join(kept)


def outside(paths: Sequence[str], specs: Sequence[str], unit: Unit) -> list[str]:
    """Of `paths`, those under no PATHSPEC of `specs` (paths from measure2)."""
    base = unit.tree.relative_to(unit.top)
    roots = [str(Path(os.path.normpath(base / s))) for s in specs]
    return [p for p in paths if not any(p == r or p.startswith(r + "/") for r in roots)]


def keep_changes(unit: Unit, specs: Sequence[str]) -> tuple[dict[str, str], list[str]]:
    """Apply DIR/changes.patch to the working tree if every path it touches is under `specs`, and
    run the suite; what happened, and the paths to commit with DIR."""
    patch = unit.dir / "changes.patch"
    if not patch.exists():
        return {"state": "none"}, []
    text = patch.read_text()
    if (mine := theirs(unit.top, text)) != text:
        if not mine:
            patch.unlink()
            return {"state": "none"}, []
        _ = patch.write_text(mine)
    paths = touched(mine)
    if not specs:
        return {"state": "refused", "why": "no --keep-changes named; left in changes.patch"}, []
    if bad := outside(paths, specs, unit):
        why = f"touches {bad[:3]} outside --keep-changes; the whole patch is refused"
        return {"state": "refused", "why": why}, []
    checked = git_run(unit.top, "apply", "--check", "--binary", str(patch))
    if checked.returncode != 0:
        return {"state": "refused", "why": f"does not apply: {checked.stderr.strip()[-300:]}"}, []
    _ = git_run(unit.top, "apply", "--binary", str(patch))
    try:
        suite = subprocess.run(
            SUITE,
            cwd=unit.tree,
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            timeout=SUITE_SECONDS,
            check=False,
        )
        passed, said = suite.returncode == 0, (suite.stdout.strip().splitlines() or [""])[-1]
    except subprocess.TimeoutExpired:
        passed, said = False, f"the suite ran past {SUITE_SECONDS} s"
    if not passed:
        _ = git_run(unit.top, "apply", "-R", "--binary", str(patch))
        return {"state": "failed", "why": f"the suite failed: {said}; taken back out"}, []
    return {"state": "applied", "suite": said}, paths


def ended_how(
    done: subprocess.CompletedProcess[str], killed: bool, result: Mapping[str, Json] | None
) -> str:
    if killed or done.returncode in (124, 137):
        return "time"
    if result is not None and result.get("subtype") == "error_max_budget_usd":
        return "cost"
    return "error" if worker.failure(done, result) else "done"


def prepare(unit: Unit, resume: bool) -> str | None:
    """Commit what the worker is given (`brief.md`, and `message.md` on a resume); a reason not
    to launch, or None."""
    given = ["brief.md", *(["message.md"] if resume else [])]
    for name in given:
        if not (unit.dir / name).is_file():
            return f"no {name} in {unit.dir}"
    paths = [f"{unit.rel}/{n}" for n in given]
    _ = commit_paths(unit.top, paths, f"{unit.tree.name}: unit {unit.dir.name}, given")
    return None


def launch_argv(
    unit: Unit, args: argparse.Namespace, session: str | None, started: float
) -> list[str]:
    seconds = int(args.minutes * 60 * bounds.stop("minutes"))
    inside = [
        "bash",
        "-c",
        INBOX.read_text(),
        "inbox",
        str(unit.top),
        str(unit.tree.relative_to(unit.top)),
    ]
    inside += [unit.rel, str(seconds), "--"]
    claude = ["-p", "--agent", AGENT, "--model", args.model, *worker.cap_args(args.usd)]
    claude += bounds.reminders(args.minutes, started)
    claude += ["--output-format", "json"]
    if session:
        claude += ["--resume", session, (unit.dir / "message.md").read_text()]
    else:
        claude += [worker.START]
    return worker.command(unit.tree, unit.dir, *claude, inside=inside)


def environment(unit: Unit, args: argparse.Namespace) -> dict[str, str]:
    seconds = int(args.minutes * 60 * bounds.stop("minutes")) + SLACK_SECONDS
    hidden = [p.resolve() for p in args.hide]
    hidden += [p.resolve() for p in args.apply if p.resolve().is_relative_to(unit.tree)]
    return {
        **os.environ,
        boxed.RUN: unit.run,
        "BOXED_OVERLAY": "1",
        "BOXED_SECONDS": str(seconds),
        "BOXED_HIDE": "\n".join(str(p) for p in hidden),
    }


def unit(args: argparse.Namespace, tree: Path = MEASURE2) -> tuple[dict[str, object], int]:
    """Launch the unit `args` names, keep what it leaves; the line to print and the exit status."""
    top = Path(git.toplevel(tree) or tree)
    u = Unit(args.dir.resolve(), tree, top)
    if not u.dir.is_relative_to(tree) or u.dir == tree or not u.dir.is_dir():
        return {"ended": "refused", "why": f"{args.dir} is not a directory in {tree}"}, 2
    if reason := prepare(u, args.resume):
        return {"ended": "refused", "why": reason}, 2
    session = last_session(u) if args.resume else None
    if args.resume and session is None:
        return {"ended": "refused", "why": f"no launch of {u.run} on record to resume"}, 2
    level, left = bounds.guard("unit", tree)
    if level == "stop":
        return {"ended": "refused", "why": "the machine has too little left", "left": left}, 2
    started, begun = now(), time.monotonic()
    argv = launch_argv(u, args, session, started.timestamp())
    planted = "".join(p.read_text() for p in args.apply)
    deadline = begun + args.minutes * 60 * bounds.stop("minutes") + SLACK_SECONDS
    try:
        done, killed = worker.run_until(argv, environment(u, args), deadline, u.dir, stdin=planted)
    except OSError as error:
        return {"ended": "refused", "why": f"cannot launch: {error}"}, 2
    _, result = worker.result_event(done.stdout)
    bill, costed = worker.bill_of(result, u.store, args.usd)
    how = ended_how(done, killed, result)
    minutes = round((time.monotonic() - begun) / 60, 2)
    restored = restore_brief(u)
    changes, paths = keep_changes(u, args.keep_changes)
    said = result.get("session_id") if result else None
    if not isinstance(said, str):  # killed before its result: the session it left, if any
        left = sorted(u.store.glob("*/*.jsonl"), key=lambda p: p.stat().st_mtime)
        said = left[-1].stem if left else None
    record = {
        "run": u.run,
        "session": said if isinstance(said, str) else session,
        "started": started.isoformat(),
        "ended": now().isoformat(),
        "how": how,
        "minutes": minutes,
        "told-minutes": args.minutes,
        "model": args.model,
        "told-usd": args.usd,
        "billed": dict(bill),
        **({} if costed else {"uncosted": True}),
        "exit": done.returncode,
        "resumed": args.resume,
        "hidden": [str(p) for p in args.hide],
        "applied": [str(p) for p in args.apply],
        "changes": changes,
        **({"brief-restored": True} if restored else {}),
        **({"stderr": done.stderr[-2000:]} if how != "done" else {}),
    }
    u.record.parent.mkdir(parents=True, exist_ok=True)
    with u.record.open("a") as out:
        _ = out.write(json.dumps(record) + "\n")
    kept = sorted(
        str(p.relative_to(u.dir))
        for p in u.dir.rglob("*")
        if p.is_file() and git_run(top, "check-ignore", "-q", str(p)).returncode != 0
    )
    message = f"{tree.name}: unit {u.dir.name}, {how}, {minutes} min, ${bill['dollars']:.4f}"
    sha = commit_paths(top, [u.rel, *paths], message)
    line: dict[str, object] = {
        "ended": how,
        "minutes": minutes,
        "dollars": round(bill["dollars"], 6),
        "kept": kept,
        "changes": changes,
        "commit": sha,
        "session": record["session"],
        "record": str(u.record),
    }
    ok = how == "done" and changes["state"] in ("none", "applied")
    return line, 0 if ok else 1


def restore_brief(u: Unit) -> bool:
    """Put back `brief.md` as committed, if the worker changed it; whether it did."""
    path = f"{u.rel}/brief.md"
    if git_run(u.top, "diff", "--quiet", "HEAD", "--", path).returncode == 0:
        return False
    _ = git_run(u.top, "checkout", "HEAD", "--", path)
    return True


def main(argv: Sequence[str] = sys.argv[1:]) -> int:
    line, status = unit(parse_args(argv))
    print(json.dumps(line))
    return status


if __name__ == "__main__":
    sys.exit(main())
