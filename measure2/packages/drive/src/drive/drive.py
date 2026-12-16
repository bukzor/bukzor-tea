"""`ratchet drive`: one turn of the driver's loop, for the first ready action, then exit.

The record is the tree as committed at `HEAD`; a run never writes it. The
turn, in order, as in `.claude/must-read.kb/when/driving-the-questions-tree.md`:

0. Take the tree's lock (`held`), and hold it to the turn's end: one turn at a
   time per tree. A turn that finds it taken stops, naming its holder.
1. Lint the record: a problem stops the turn before anything is launched.
   What the working tree holds and `HEAD` does not is never read.
2. The spend limit: none left, or no limit, stops.
3. `next`: the first ready action, or a stop when there is none.
4. Copy the run's view of the record (`view`), and launch `claude -p --agent
   task-ACTION --output-format json START` in the run's directory, PATH, in
   the box (`box`, `launch`): the copy bound at the tree's real path and only
   PATH writable in it, a git directory holding only the view's file givens,
   and a transcript store that only this run and its resume share. The run
   is told its definition, `.claude/agents/task-ACTION.md` beside the tree,
   and the tree's `CLAUDE.md`, which claude loads because PATH is below it.
   A person restarts a run with `cd PATH && claude --agent task-ACTION`.
5. Record the run, from the result event: its `session_id` is the agent, and
   what it was billed goes in `billed`.
6. Judge the copy against the record (`judge`): a path the run added that its
   action may add (`carry.judge.WRITE_SETS`) is to be carried; everything else is
   dropped. Lint the record with those additions. If it has problems under the
   run's directory, resume the run's session once (`claude -p --resume
   SESSION --output-format json`, in the same box and copy) with those as the
   prompt, add what the resume was billed to the run's record, keep the
   problems sent in it (`resumed-for`), judge and lint again. Problems
   elsewhere are not the run's, and are not sent to it.
7. Before it carries an `accepted` verdict, rerun the answer's `check` in the
   box, on a throwaway copy of its view of the record plus the additions.
8. Carry: copy the additions into the working tree and commit them by name
   with the run's record, the record over any ignore rule. A run that failed,
   whose additions still fail lint, or whose accepted verdict's check failed
   the rerun has nothing carried. The record is always committed, and lists
   each path dropped and why (`dropped`).

Output is JSON lines. A turn that launched prints one line naming the run
(`ran`, `path`, `record`, `agent`, `minutes`, `tokens`, `dollars`).
Each stop prints a line with `stop` (the reason) and the output that raised it:

  before a launch:  locked, lint, limit, nothing-ready, transcripts, launch
  after a launch:   judge, lint, check, commit

A `transcripts` stop holds the numbers (`times`, `entries`, `bytes` and what was expected):
the transcripts kept for the tree take ten times what its runs on record should
(`box.boxed.held`). At twice, a turn warns on stderr and goes on. Nothing is deleted.

A `lint` stop holds the problems under the run's directory in `own` and the
rest in `elsewhere` (before a launch, all of them), and `resume-failed`. A
`check` stop holds the rerun's `exit`. A `judge` stop holds the `error` raised
while judging what the run left: then nothing is carried, and the record says
so (`judge-failed`). After a launch every step is still taken, so the run's
record is committed whatever it left; a path the working tree or git refuses
is dropped alone (`refused`), and if git refuses the commit whole, the record
is committed without the carried paths. Only then are the stops printed.
Exit 0 if there was none, else 1. Beyond the one resume, nothing is repaired
or retried.
"""

from __future__ import annotations

import datetime
import fcntl
import json
import math
import os
import re
import secrets
import shutil
import signal
import subprocess
import tempfile
import time
from collections.abc import Iterator, Mapping, Sequence
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
from typing import Literal, TypedDict

from record import derive, git, lint, tree
from record.derive import Action
from record.run_record import write_run_record
from record.tree import File, Files, Json, Node

from box import boxed
from carry import commit, judge, view
from carry.judge import Reason

from . import lend

type Row = Mapping[str, object]

# The box a run is launched in; a test puts a stand-in here.
BOXED = boxed.BOXED
CHECK = 'cd "$1" && exec ./check'
# The owner's token accounting, which prices a transcript store when a run printed no bill.
CLAUDE_TOKENS = shutil.which("claude-tokens")
CLAUDE_TOKENS_COST = shutil.which("claude-tokens-cost")
# How long a run and its resume are told they have, against how long the driver lets them have.
BOUND = 2
CHECK_SECONDS = 60  # how long a check's rerun may take before it counts as failed
GRACE = 5.0  # seconds to collect what a killed run printed, before giving up on it
# A headless run's prompt. `claude -p` needs one; what the run is to do is its definition's.
START = "Begin."


def now() -> datetime.datetime:
    return datetime.datetime.now().astimezone().replace(microsecond=0)


def run(*argv: str, env: Mapping[str, str] | None = None) -> subprocess.CompletedProcess[str]:
    """Run `argv` to its end, its output captured; stdin is empty, since `claude -p` reads it."""
    return subprocess.run(
        argv, stdin=subprocess.DEVNULL, capture_output=True, text=True, check=False, env=env
    )


def run_until(
    argv: Sequence[str], env: Mapping[str, str], deadline: float, cwd: Path
) -> tuple[subprocess.CompletedProcess[str], bool]:
    """Run `argv` in `cwd` as `run` does, but kill it, and everything it started in its process
    group, when `time.monotonic()` reaches `deadline`. Returns what it printed and whether it
    was killed.

    Raises `OSError` if it cannot be started.
    """
    process = subprocess.Popen(
        argv,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        env=env,
        cwd=cwd,
        start_new_session=True,
    )
    killed = False
    try:
        out, err = process.communicate(timeout=max(deadline - time.monotonic(), 0))
    except subprocess.TimeoutExpired:
        killed = True
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        process.kill()
        try:
            out, err = process.communicate(timeout=GRACE)
        except subprocess.TimeoutExpired:
            out, err = "", ""
    return subprocess.CompletedProcess(argv, process.returncode, out, err), killed


def price(store: Path) -> Mapping[str, int | float] | None:
    """What the transcripts in `store` cost, as `claude-tokens | claude-tokens-cost` prices them,
    in the form of `billed`; None if there are none, or the tools cannot price them all."""
    if not CLAUDE_TOKENS or not CLAUDE_TOKENS_COST or not any(store.rglob("*.jsonl")):
        return None
    with tempfile.TemporaryDirectory(prefix="ratchet-price-") as scratch:
        (Path(scratch) / "run").symlink_to(store.resolve())
        counted = run(CLAUDE_TOKENS, scratch)
        if counted.returncode != 0:
            return None
        done = subprocess.run(
            [CLAUDE_TOKENS_COST],
            input=counted.stdout,
            capture_output=True,
            text=True,
            check=False,
        )
    lines = done.stdout.splitlines()
    if done.returncode != 0 or not lines:
        return None
    header = lines[0].split("\t")
    rows = [dict(zip(header, line.split("\t"))) for line in lines[1:] if line.strip()]
    try:
        cost = sum(float(row["cost_usd"]) for row in rows)

        def count(column: str) -> int:
            return sum(int(row[column]) for row in rows)

        total = {
            "input-tokens": count("input"),
            "output-tokens": count("output"),
            "cache-read-input-tokens": count("cache_read"),
            "cache-creation-input-tokens": count("cache_create"),
        }
    except (KeyError, ValueError):
        return None
    return {**total, "dollars": round(cost, 6)} if rows and math.isfinite(cost) else None


def launch(root: Path, directory: Path, *args: str) -> list[str]:
    """The command that runs `claude ARGS` for a run on `directory` of the tree at `root`,
    to be started in `directory`.

    It runs in the box (`bin/boxed`) that the caller's environment names (`box`): a
    copy of the run's view at the tree's path, read-only but for `directory`; its
    file givens; and a transcript store of the run's own, so a resume launched in
    the same box finds the run. A box that fails to start is a failed launch; there
    is no unboxed one.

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


def bill_of(
    result: Mapping[str, Json] | None, store: Path, cap: float | None
) -> tuple[Mapping[str, int | float], bool]:
    """What a launch cost, and whether that was read: the result event's bill; failing that,
    its transcripts priced (`price`); failing that, uncosted: under a limit in dollars, its
    `cap`; under one in tokens, nothing here (`told_tokens` charges it)."""
    if result is not None and isinstance(result.get("total_cost_usd"), (int, float)):
        return billed(result), True
    if priced := price(store):
        return priced, True
    return (
        {**billed(result or {}), "dollars": cap} if cap is not None else billed(result or {})
    ), False


RESUME = """\
`ratchet lint` reports these problems in the tree you just wrote to, one JSON
line each. Correct your own records so that they pass, and change nothing
else: no other file, and no conclusion of yours.

"""


def failure(
    done: subprocess.CompletedProcess[str], result: Mapping[str, Json] | None
) -> dict[str, Json] | None:
    """What a run's record says of its ending in error (`run-failed`), or None if it did not.

    A run that started and printed no result event ended in error.
    """
    if result is None or result.get("is_error") is True or done.returncode != 0:
        said = result.get("result") if result else None
        return {
            "exit": done.returncode,
            "is-error": result.get("is_error") if result else None,
            "result": said if isinstance(said, str) else None,
            "stderr": done.stderr,
        }
    return None


@contextmanager
def box(
    root: Path, record: Files, directory: Path, run: str | None = None
) -> Iterator[tuple[Path, dict[str, str]]]:
    """A throwaway copy of the view of `directory` (`view`) in the tree at `root`, whose files
    are `record`, and the environment for `bin/boxed` that lends that copy, a git directory
    of its file givens only (`git.lend`), and, if `run` names one, the run's own transcripts.
    """
    repo = git.toplevel(root) or root
    prefix = "" if root == repo else str(root.relative_to(repo))
    seen = view.view(record, str(directory.relative_to(root)), prefix)
    with tempfile.TemporaryDirectory(prefix="ratchet-box-") as scratch:
        copy = Path(scratch) / "tree"
        (copy / directory.relative_to(root)).mkdir(parents=True)
        tree.write_files(copy, seen)
        lent = Path(scratch) / "git"
        lend.lend(repo, lent, view.given_files(seen))
        env = {**os.environ, boxed.COPY: str(copy), boxed.GIT: str(lent)}
        env = {**env, boxed.RUN: run} if run else env
        yield copy, env


class CheckRun(TypedDict):
    exit: int | None
    seconds: float


def timed_check(
    argv: Sequence[str], cwd: Path | None = None, env: Mapping[str, str] | None = None
) -> CheckRun:
    """Run a check by `argv` to its end or `CHECK_SECONDS`; an overrun exits None."""
    started = time.monotonic()
    try:
        done = subprocess.run(
            argv,
            cwd=cwd,
            env=env,
            stdin=subprocess.DEVNULL,
            capture_output=True,
            timeout=CHECK_SECONDS,
        )
    except subprocess.TimeoutExpired:
        status = None
    else:
        status = done.returncode
    return {"exit": status, "seconds": round(time.monotonic() - started, 3)}


def rerun_check(root: Path, files: Files, directory: Path) -> CheckRun:
    """`directory`'s check, rerun in the box on a throwaway copy of its view of `files` (the
    tree at `root`): its exit status, None if it cannot run or overruns, and its seconds."""
    with box(root, files, directory) as (copy, env):
        if not os.access(copy / directory.relative_to(root) / "check", os.X_OK):
            return {"exit": None, "seconds": 0.0}
        argv = [str(BOXED), str(root), str(directory), "--", "sh", "-c", CHECK, "check"]
        return timed_check([*argv, str(directory)], env=env)


def shown(root_arg: str, root: Node, path: Path) -> str:
    """`path`, beneath the tree's root, as a path from where the tree was named `root_arg`."""
    return os.path.normpath(os.path.join(root_arg, path.relative_to(root.path)))


@dataclass(frozen=True)
class Turn:
    """What a turn knows once it has chosen its action: the record, and where it shows paths."""

    arg: str
    record: Files
    root: Node
    action: Action
    node: Node
    cap: float | None = None  # the dollars left of a limit in dollars, or None under another
    tokens_left: int | None = None  # the tokens left of a limit in tokens, or None under another

    def shown(self, path: Path) -> str:
        return shown(self.arg, self.root, path)

    @property
    def directory(self) -> str:
        return str(self.node.path.relative_to(self.root.path))

    @property
    def question(self) -> Node:
        found = self.node if self.node.kind == "q" else tree.find(self.root, self.node.path.parent)
        assert found is not None, self.node.path
        return found

    def problems(self, files: Files) -> tuple[Sequence[Row], Sequence[Row]]:
        """The problems of the tree that `files` make: those under the run's directory, and the rest."""
        found = lint.lint(tree.from_files(self.root.path, files), git.toplevel(self.root.path))
        rows = [
            (p["path"].is_relative_to(self.node.path), {**p, "path": self.shown(p["path"])})
            for p in found
        ]
        return [r for own, r in rows if own], [r for own, r in rows if not own]


def lint_stop(own: Sequence[Row], elsewhere: Sequence[Row], failed: Row | None) -> Row:
    return {"stop": "lint", "own": own, "elsewhere": elsewhere, "resume-failed": failed}


def choose(root_arg: str) -> Turn | Row:
    """The turn's action on the record at `root_arg`, or the stop that comes before a launch."""
    path = Path(root_arg).resolve()
    record = tree.committed_files(path)
    root = tree.from_files(path, record)
    problems = lint.lint(root, git.toplevel(path))
    if problems:
        return lint_stop(
            [], [{**p, "path": shown(root_arg, root, p["path"])} for p in problems], None
        )
    spend = derive.spend(root)
    if spend["remaining"] is None or spend["remaining"] <= 0:
        return {"stop": "limit", **spend}
    ready = derive.next_actions(root)
    if not ready:
        stalled = [
            {"action": a, "role": derive.ROLE[a], "path": shown(root_arg, root, n.path)}
            for a, n in derive.stalled_actions(root)
        ]
        return {"stop": "nothing-ready", "stalled": stalled}
    action, node = ready[0]
    cap = spend["remaining"] if spend["unit"] == "dollars" else None
    left = None if spend["unit"] == "dollars" else max(int(spend["remaining"]), 0)
    return Turn(root_arg, record, root, action, node, cap, left)


@contextmanager
def held(root: Path) -> Iterator[Json]:
    """The lock on the tree at `root`, held while the context lasts: None if this process took
    it, else what its holder wrote of itself (`pid`, `since`).

    It is a `flock` on a file in the repository's git directory, named for the tree, so it
    is released when its holder exits, however it exits.
    """
    gitdir = git.git(root, "rev-parse", "--absolute-git-dir").stdout.strip()
    path = Path(gitdir) / "ratchet-drive" / (re.sub(r"[^A-Za-z0-9]", "-", str(root)) + ".lock")
    path.parent.mkdir(exist_ok=True)
    fd = os.open(path, os.O_RDWR | os.O_CREAT, 0o644)
    try:
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            try:
                holder: Json = json.loads(path.read_text())
            except ValueError:
                holder = "unknown"
            yield holder
            return
        os.ftruncate(fd, 0)
        _ = os.write(fd, json.dumps({"pid": os.getpid(), "since": now().isoformat()}).encode())
        yield None
    finally:
        os.close(fd)


def turn(root_arg: str) -> tuple[Sequence[Row], int]:
    """Take one turn on the tree at `root_arg`; return the lines to print and the exit status."""
    with held(Path(root_arg).resolve()) as holder:
        if holder is not None:
            return [{"stop": "locked", "held-by": holder}], 1
        chosen = choose(root_arg)
        if not isinstance(chosen, Turn):
            return [chosen], 1
        if (big := watch(chosen.root)).level == "stop":
            return [{"stop": "transcripts", **big.fields()}], 1
        started = now()
        begun = time.monotonic()
        run = f"{started:%Y%m%dT%H%M%S}-{secrets.token_hex(4)}"
        with box(chosen.root.path, chosen.record, chosen.node.path, run) as (copy, env):
            rows, status = launched(chosen, copy, env, started, begun, run)
        # The copy and the lent git directory went with `box`. The run's transcripts stay,
        # whatever the turn: they are the record for audit, and nothing here removes one.
        return rows, status


def watch(root: Node) -> boxed.Held:
    """What the transcripts kept for the tree at `root` take against what its runs on record
    should take, with a warning on stderr at twice and more."""
    runs = sum(1 for _ in derive.run_records(root))
    return boxed.warn(boxed.held([boxed.store(root.path)], runs))


def cap_args(cap: float | None) -> list[str]:
    """`claude`'s arguments that stop a run at `cap` dollars; none under a limit in tokens."""
    return [] if cap is None else ["--max-budget-usd", f"{cap:.6f}"]


def launched(
    t: Turn,
    copy: Path,
    env: Mapping[str, str],
    started: datetime.datetime,
    begun: float,
    run_id: str,
) -> tuple[Sequence[Row], int]:
    """Launch the turn's run in the box `env` names, on `copy` of its view, judge it, and carry
    what it may add.

    The run and its resume share `BOUND` times the question's `budget-minutes` from `started`
    (`begun` on the monotonic clock): at that bound the box is killed. Each is passed
    `--max-budget-usd` for what is left of the limit. Either bound stops the run's endings from
    being carried, and the record's `stopped-by` names it.
    """
    role = derive.ROLE[t.action]
    path = t.shown(t.node.path)
    before = tree.read_files(copy)
    budget = derive.budget_minutes(t.question)
    bound = BOUND * budget
    deadline = begun + bound * 60
    store = boxed.transcripts(t.root.path, run_id)
    argv = launch(
        t.root.path,
        t.node.path,
        "-p",
        "--agent",
        f"task-{t.action}",
        *cap_args(t.cap),
        "--output-format",
        "json",
        START,
    )
    try:
        done, killed = run_until(argv, env, deadline, t.node.path)
    except OSError as error:
        return [{"stop": "launch", "command": argv, "error": str(error)}], 1
    began, result = result_event(done.stdout)
    # A box that failed to start exits with a small status and leaves nothing: no launch. A
    # process a signal ended (negative, or 128 and up) may have spent, so it is recorded.
    signaled = done.returncode < 0 or done.returncode >= 128
    if result is None and not began and not killed and not signaled and not any(store.rglob("*")):
        return [{"stop": "launch", "command": argv, "recorded": False, **output(done)}], 1
    bill, costed = bill_of(result, store, t.cap)
    # An uncosted run is charged its told budget: under a limit in tokens, all that was left.
    extra = 0 if costed or t.tokens_left is None else t.tokens_left
    session = result.get("session_id") if result else None
    agent = session if isinstance(session, str) and session else "unknown"
    stopped: Literal["time", "cost"] | None = "time" if killed else None
    if result is not None and result.get("subtype") == "error_max_budget_usd":
        stopped = "cost"

    def run_record(ended: datetime.datetime, bill: Mapping[str, int | float]) -> dict[str, Json]:
        """The record as of `ended`, the minutes and the end kept inside the bound."""
        ended = min(ended, started + datetime.timedelta(minutes=bound))
        minutes = min(round((ended - started).total_seconds() / 60, 2), bound)
        return {
            "role": role,
            "agent": agent,
            "started": started.isoformat(),
            "ended": ended.isoformat(),
            "minutes": minutes,
            "tokens": sum(v for k, v in bill.items() if k != "dollars") + extra,
            "billed": bill,
            **({} if costed else {"uncosted": True}),
            "budget-minutes": budget,
            "saw": t.node.digest,
            **({"stopped-by": stopped} if stopped else {}),
        }

    failed = failure(done, result)
    if failed is None and stopped is not None:
        failed = {"exit": done.returncode, "is-error": None, "result": None, "stderr": done.stderr}
    record = {**run_record(now(), bill), **({"run-failed": failed} if failed else {})}
    written = write_run_record(t.node.path, record, taken=t.node.files)
    name = str(written.relative_to(t.root.path))
    stops: list[Row] = []

    def judged() -> tuple[dict[str, File], list[tuple[str, Reason]], Sequence[Row], Sequence[Row]]:
        carried, dropped = judge.judge_copy(t.action, t.root.path, t.directory, before, copy)
        files = {**t.record, **carried, name: tree.read_file(written)}
        return carried, dropped, *t.problems(files)

    try:
        carried, dropped, own, elsewhere = judged()
        resume_failed: Row | None = None
        left = None if t.cap is None else t.cap - bill["dollars"]
        if (
            own
            and not failed
            and (deadline <= time.monotonic() or (left is not None and left <= 0))
        ):
            resume_failed = {"skipped": "the run's time or spend is used up"}
        elif own and not failed:
            lines = "".join(json.dumps(p) + "\n" for p in own)
            resume = launch(
                t.root.path,
                t.node.path,
                "-p",
                "--resume",
                agent,
                *cap_args(left),
                "--output-format",
                "json",
            )
            try:
                resumed, killed = run_until([*resume, RESUME + lines], env, deadline, t.node.path)
            except OSError as error:
                resumed = subprocess.CompletedProcess(resume, 127, "", str(error))
                killed = False
            _, again = result_event(resumed.stdout)
            if again is not None and isinstance(again.get("total_cost_usd"), (int, float)):
                more = billed(again)
                bill = {k: v + more.get(k, 0) for k, v in bill.items()}
            else:
                # The run's store holds both runs: what it prices to is the bill of both.
                both = price(store)
                if both is not None and both["dollars"] >= bill["dollars"]:
                    bill, extra, costed = both, 0, True
                elif left is not None:
                    bill = {**bill, "dollars": bill["dollars"] + left}
                    costed = False
                elif both is not None:
                    bill, extra, costed = both, 0, True
                else:
                    costed = False
            if not costed and t.tokens_left is not None:
                spent_tokens = sum(v for k, v in bill.items() if k != "dollars")
                extra = max(t.tokens_left - spent_tokens, 0)
            if killed:
                stopped = "time"
            if again is not None and again.get("subtype") == "error_max_budget_usd":
                stopped = "cost"
            sent: list[Json] = [{str(k): str(v) for k, v in p.items()} for p in own]
            record = {**run_record(now(), bill), "resumed": True, "resumed-for": sent}
            if stopped:
                failed = {
                    "exit": resumed.returncode,
                    "is-error": None,
                    "result": None,
                    "stderr": "",
                }
                record = {**record, "run-failed": failed}
            _ = write_run_record(t.node.path, record, written)
            carried, dropped, own, elsewhere = judged()
            if again is None or failure(resumed, again):
                resume_failed = {"command": resume, **output(resumed)}
        whole: Reason | None = "run-failed" if failed or stopped else None
        if whole is None and (own or elsewhere or resume_failed):
            stops.append(lint_stop(own, elsewhere, resume_failed))
            whole = "lint"
        verdict = carried.get(f"{t.directory}/verdict.yaml")
        if whole is None and verdict and verdict_of(verdict) == "accepted":
            status = rerun_check(t.root.path, {**t.record, **carried}, t.node.path)["exit"]
            record = {**record, "check-rerun-exit": status}
            if status != 0:
                stops.append({"stop": "check", "exit": status})
                whole = "check"
        if whole is not None:
            dropped.extend((n, whole) for n in carried)
            carried = {}
    except Exception as error:  # noqa: BLE001  whatever the run left, its bill is committed
        record = {**record, "judge-failed": repr(error)}
        carried, dropped = {}, []
        stops = [{"stop": "judge", "error": repr(error)}]
    if dropped:
        record = {
            **record,
            "dropped": [{"path": t.shown(t.root.path / n), "reason": r} for n, r in dropped],
        }
    kept, refused = commit.stage(t.root.path, t.shown, carried)
    dropped.extend((n, "refused") for n in refused)
    message = f"{t.root.path.name}: {role} {t.directory}"
    for tried in (kept, []):
        if dropped:
            record = {
                **record,
                "dropped": [{"path": t.shown(t.root.path / n), "reason": r} for n, r in dropped],
            }
        _ = write_run_record(t.node.path, record, written)
        committed = commit.commit([t.shown(t.root.path / n) for n in [*tried, name]], message)
        if committed is None or not tried:
            break
        # git refused the commit whole: take the carried back out, and commit the record alone
        commit.unstage(t.root.path, t.shown, tried)
        dropped.extend((n, "refused") for n in tried)
    if committed:
        stops.append(committed)
    ran: Row = {
        **({"run-failed": failed} if failed else {}),
        **({"stopped-by": stopped} if stopped else {}),
        "ran": role,
        "path": path,
        "record": t.shown(written),
        "agent": record["agent"],
        "minutes": record["minutes"],
        "tokens": record["tokens"],
        "dollars": round(bill["dollars"], 6),
    }
    return [ran, *stops], 1 if stops else 0


def verdict_of(file: File) -> str:
    """The `verdict` a `verdict.yaml` gives, or the empty string if it gives none."""
    try:
        value = tree.parse("verdict.yaml", file.data)
    except ValueError:
        return ""
    verdict = value.get("verdict") if isinstance(value, Mapping) else None
    return verdict if isinstance(verdict, str) else ""
