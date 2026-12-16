"""One boxed worker, started and ended: the command that runs `claude` in `bin/boxed`, the kill at
its deadline, the dollar cap, and reading its bill from what it printed or left.

[!DRAFT] agent-authored 2026-12-16, unit 030 of the trust plan, vetoable: moved out of
`drive.drive` unchanged, so that `ratchet drive` (a role run) and `unit` (a sitting's unit)
start a worker by the same code. What a worker is told and when it is stopped is
`launch.bounds`.
"""

from __future__ import annotations

import json
import math
import os
import shutil
import signal
import subprocess
import time
from collections.abc import Mapping, Sequence
from pathlib import Path

from box import boxed
from record.tree import Json

from . import bounds

type Row = Mapping[str, object]

# The box a run is launched in; a test puts a stand-in here.
BOXED = boxed.BOXED
# The owner's token accounting, which prices a transcript store when a run printed no bill.
CLAUDE_TOKENS = shutil.which("claude-tokens")
CLAUDE_TOKENS_COST = shutil.which("claude-tokens-cost")
GRACE = 5.0  # seconds to collect what a killed run printed, before giving up on it
# A headless run's prompt. `claude -p` needs one; what the run is to do is its definition's.
START = "Begin."


def run(*argv: str, env: Mapping[str, str] | None = None) -> subprocess.CompletedProcess[str]:
    """Run `argv` to its end, its output captured; stdin is empty, since `claude -p` reads it."""
    return subprocess.run(
        argv, stdin=subprocess.DEVNULL, capture_output=True, text=True, check=False, env=env
    )


def run_until(
    argv: Sequence[str],
    env: Mapping[str, str],
    deadline: float,
    cwd: Path,
    stdin: str | None = None,
) -> tuple[subprocess.CompletedProcess[str], bool]:
    """Run `argv` in `cwd` as `run` does, but kill it, and everything it started in its process
    group, when `time.monotonic()` reaches `deadline`. Returns what it printed and whether it
    was killed. `stdin`, if given, is written to it; else its stdin is empty.

    Raises `OSError` if it cannot be started.
    """
    process = subprocess.Popen(
        argv,
        stdin=subprocess.DEVNULL if stdin is None else subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        env=env,
        cwd=cwd,
        start_new_session=True,
    )
    killed = False
    try:
        out, err = process.communicate(stdin, timeout=max(deadline - time.monotonic(), 0))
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
    # The store is laid out as `~/.claude/projects` is, since the box shows it there: a directory
    # per working directory, holding the sessions; it is what `claude-tokens` reads.
    counted = run(CLAUDE_TOKENS, str(store.resolve()))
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


def command(root: Path, directory: Path, *args: str, inside: Sequence[str] = ()) -> list[str]:
    """The command that runs `claude ARGS` for a run on `directory` of the tree at `root`,
    to be started in `directory`; inside the box, as the argument of `inside` if given (a
    wrapper that runs the rest).

    It runs in the box (`bin/boxed`) that the caller's environment names (`drive.box`): a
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
    return [str(BOXED), str(root), str(directory), "--", *inside, *claude, *args]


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


def cap_args(cap: float | None) -> list[str]:
    """`claude`'s arguments that stop a run told `cap` dollars at the multiple of it that
    `bounds.yaml` sets; none under a limit in tokens."""
    return [] if cap is None else ["--max-budget-usd", f"{cap * bounds.stop('dollars'):.6f}"]
