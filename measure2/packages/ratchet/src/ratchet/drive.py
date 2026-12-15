"""`ratchet drive`: one turn of the driver's loop, for the first ready action, then exit.

The turn, in order, as in `.claude/must-read.kb/when/driving-the-questions-tree.md`:

1. Lint the tree: a problem stops the turn before anything is launched. Then
   commit whatever in the tree is uncommitted: records an earlier turn left
   when it stopped on `lint`, which `next` and `spend` already count.
2. The spend limit: none left, or no limit, stops.
3. `next`: the first ready action, or a stop when there is none.
4. Launch `claude -p --agent task-ROLE --output-format json`, with the prompt
   `Your directory: PATH` and nothing else, from the current directory, in
   the box (`launch`).
5. Record the run, from the result event: its `session_id` is the agent, and
   what it was billed goes in `billed`.
6. Lint the tree. If it has problems under the run's directory, resume the
   run's session once (`claude -p --resume SESSION --output-format json`, in
   the same box) with those as the prompt, add what the resume was billed to
   the run's record, keep the problems sent in it (`resumed-for`), and lint
   again.
   Problems elsewhere are not the run's, and are not sent to it.
7. Commit the run's directory, only if the tree now lints clean.

Output is JSON lines. A turn that launched prints one line naming the run
(`ran`, `path`, `record`, `agent`, `minutes`, `tokens`, `dollars`).
Each stop prints a line with `stop` (the reason) and the output that raised it:

  before a launch:  lint, commit, limit, nothing-ready, launch
  after a launch:   run-failed, lint, commit

A `lint` stop holds the problems under the run's directory in `own` and the
rest in `elsewhere` (before a launch, all of them), and `resume-failed`.
After a launch every step is still taken, so the run is recorded and committed
whatever it left, except that a tree that still fails lint is not committed:
`lint` leaves the run's files in the working tree, for the first turn that
finds the tree clean to commit. Only then are the stops printed. Exit 0 if
there was none, else 1. Beyond the one resume, nothing is repaired, retried or
reverted.
"""

from __future__ import annotations

import datetime
import json
import os
import subprocess
from collections.abc import Mapping, Sequence
from pathlib import Path

import yaml

from . import derive, git, lint, schemas, tree
from .tree import Json

type Row = Mapping[str, object]

BOXED = Path(__file__).resolve().parents[4] / "bin/boxed"


def now() -> datetime.datetime:
    return datetime.datetime.now().astimezone().replace(microsecond=0)


def run(*argv: str) -> subprocess.CompletedProcess[str]:
    """Run `argv` to its end, its output captured; stdin is empty, since `claude -p` reads it."""
    return subprocess.run(
        argv, stdin=subprocess.DEVNULL, capture_output=True, text=True, check=False
    )


def launch(root: Path, directory: Path, *args: str) -> list[str]:
    """The command that runs `claude ARGS` for a run on `directory` of the tree at `root`.

    It runs in the box (`bin/boxed`): the tree read-only, `directory` writable,
    and a transcript store of the tree's own, so a resume launched the same way
    finds the run. Every role writes only in the directory it is launched on:
    propose its `q=`, work and accept their `a=`. A box that fails to start is
    a failed launch; there is no unboxed one.

    The box loads none of the owner's settings, so the permission check would
    refuse a role even its own directory: permissions are skipped, here and
    nowhere else, since the box is what bounds the run. What that leaves open
    is `process-cases.kb/2026-12-15-003-what-the-flag-loses.md`. `--verbose`
    makes `--output-format json` the list of events that `result_event` reads.
    """
    claude = ["claude", "--dangerously-skip-permissions", "--verbose"]
    return [str(BOXED), str(root), str(directory), "--", *claude, *args]


def output(done: subprocess.CompletedProcess[str]) -> Row:
    return {"exit": done.returncode, "stdout": done.stdout, "stderr": done.stderr}


def result_event(stdout: str) -> tuple[bool, Mapping[str, Json] | None]:
    """Whether the run's output shows it started, and its result event if it has one."""
    try:
        events: Json = json.loads(stdout)  # pyright: ignore[reportAny]
    except json.JSONDecodeError:
        return False, None
    if not isinstance(events, list):
        return False, None
    started = any(isinstance(e, Mapping) and e.get("type") == "system" for e in events)
    results = [e for e in events if isinstance(e, Mapping) and e.get("type") == "result"]
    return started or bool(results), results[-1] if results else None


def billed(result: Mapping[str, Json]) -> Mapping[str, int | float]:
    usage = result.get("usage")
    usage = usage if isinstance(usage, Mapping) else {}

    def count(key: str) -> int:
        value = usage.get(key)
        return value if isinstance(value, int) else 0

    cost = result.get("total_cost_usd")
    return {
        "input-tokens": count("input_tokens"),
        "output-tokens": count("output_tokens"),
        "cache-read-input-tokens": count("cache_read_input_tokens"),
        "cache-creation-input-tokens": count("cache_creation_input_tokens"),
        "dollars": cost if isinstance(cost, (int, float)) else 0.0,
    }


def write_run_record(directory: Path, record: Mapping[str, Json], path: Path | None = None) -> Path:
    """Write `record` at `path`, or as the next `run.ROLE.N.yaml` in `directory`; it must validate."""
    errors = [e.message for e in schemas.validator("run").iter_errors(record)]
    assert not errors, (directory, errors)
    if path is None:
        role = record["role"]
        n = 1
        while (directory / f"run.{role}.{n}.yaml").exists():
            n += 1
        path = directory / f"run.{role}.{n}.yaml"
    _ = path.write_text(yaml.safe_dump(dict(record), sort_keys=False))
    return path


RESUME = """\
`ratchet lint` reports these problems in the tree you just wrote to, one JSON
line each. Correct your own records so that they pass, and change nothing
else: no other file, and no conclusion of yours.

"""


def failure(done: subprocess.CompletedProcess[str], result: Mapping[str, Json]) -> Row | None:
    if result.get("is_error") is True or done.returncode != 0:
        return {
            "stop": "run-failed",
            "exit": done.returncode,
            "is_error": result.get("is_error"),
            "result": result.get("result"),
            "stderr": done.stderr,
        }
    return None


def commit(path: str, message: str) -> Row | None:
    """Commit only `path`, whatever else is staged; a stop if git refuses."""
    for argv in (
        ["git", "add", "--", path],
        ["git", "commit", "--quiet", "-m", message, "--", path],
    ):
        done = run(*argv)
        if done.returncode != 0:
            return {"stop": "commit", "command": argv, **output(done)}
    return None


def turn(root_arg: str) -> tuple[Sequence[Row], int]:
    """Take one turn on the tree at `root_arg`; return the lines to print and the exit status."""
    root = tree.load(Path(root_arg).resolve())

    def shown(path: Path) -> str:
        return os.path.normpath(os.path.join(root_arg, path.relative_to(root.path)))

    def lint_problems(under: Path | None) -> tuple[Sequence[Row], Sequence[Row]]:
        """The tree's problems: those under `under`, and the rest."""
        problems = lint.lint(tree.load(root.path), git.toplevel(root.path))
        rows = [
            (bool(under and p["path"].is_relative_to(under)), {**p, "path": shown(p["path"])})
            for p in problems
        ]
        return [r for own, r in rows if own], [r for own, r in rows if not own]

    def lint_stop(own: Sequence[Row], elsewhere: Sequence[Row], failed: Row | None) -> Row:
        return {"stop": "lint", "own": own, "elsewhere": elsewhere, "resume-failed": failed}

    _, problems = lint_problems(None)
    if problems:
        return [lint_stop([], problems, None)], 1
    if run("git", "status", "--porcelain", "--", root_arg).stdout:
        if committed := commit(root_arg, f"{root.path.name}: commit what an earlier turn left"):
            return [committed], 1
    spend = derive.spend(root)
    if spend["remaining"] is None or spend["remaining"] <= 0:
        return [{"stop": "limit", **spend}], 1
    ready = derive.next_actions(root)
    if not ready:
        return [{"stop": "nothing-ready"}], 1
    action, node = ready[0]
    role = derive.ROLE[action]
    path = shown(node.path)
    started = now()
    prompt = f"Your directory: {path}"
    argv = launch(
        root.path, node.path, "-p", "--agent", f"task-{role}", "--output-format", "json", prompt
    )
    try:
        done = run(*argv)
    except OSError as error:
        return [{"stop": "launch", "command": argv, "error": str(error)}], 1
    began, result = result_event(done.stdout)
    if result is None:
        reason = "run-failed" if began else "launch"
        return [{"stop": reason, "command": argv, "recorded": False, **output(done)}], 1
    ended = now()
    bill = billed(result)
    question = node if node.kind == "q" else tree.load_node(node.path.parent, "q")
    session = result.get("session_id")
    agent = session if isinstance(session, str) and session else "unknown"

    def run_record(ended: datetime.datetime, bill: Mapping[str, int | float]) -> dict[str, Json]:
        return {
            "role": role,
            "agent": agent,
            "started": started.isoformat(),
            "ended": ended.isoformat(),
            "minutes": round((ended - started).total_seconds() / 60, 2),
            "tokens": sum(v for k, v in bill.items() if k != "dollars"),
            "billed": bill,
            "budget-minutes": derive.budget_minutes(question),
        }

    record = run_record(ended, bill)
    written = write_run_record(node.path, record)
    stops: list[Row] = []
    if failed := failure(done, result):
        stops.append(failed)

    own, elsewhere = lint_problems(node.path)
    resume_failed: Row | None = None
    if own and not failed:
        lines = "".join(json.dumps(p) + "\n" for p in own)
        resume = launch(
            root.path, node.path, "-p", "--resume", agent, "--output-format", "json", RESUME + lines
        )
        resumed = run(*resume)
        _, again = result_event(resumed.stdout)
        more: Mapping[str, int | float] = billed(again) if again else {}
        bill = {k: v + more.get(k, 0) for k, v in bill.items()}
        sent: list[Json] = [{str(k): str(v) for k, v in p.items()} for p in own]
        record = {**run_record(now(), bill), "resumed": True, "resumed-for": sent}
        _ = write_run_record(node.path, record, written)
        own, elsewhere = lint_problems(node.path)
        if again is None or failure(resumed, again):
            resume_failed = {"command": resume[:-1], **output(resumed)}
    if own or elsewhere or resume_failed:
        stops.append(lint_stop(own, elsewhere, resume_failed))
    elif committed := commit(path, f"{root.path.name}: {role} {node.path.relative_to(root.path)}"):
        stops.append(committed)
    ran: Row = {
        "ran": role,
        "path": path,
        "record": shown(written),
        "agent": record["agent"],
        "minutes": record["minutes"],
        "tokens": record["tokens"],
        "dollars": round(bill["dollars"], 6),
    }
    return [ran, *stops], 1 if stops else 0
