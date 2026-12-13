"""`ratchet drive`: one turn of the driver's loop, for the first ready action, then exit.

The turn, in order, as in `.claude/must-read.kb/when/driving-the-questions-tree.md`:

1. The spend limit: none left, or no limit, stops.
2. The allowance: `claude-usage-rate --since SINCE`; a `projected at reset:`
   over 100% stops. Without `--since`, plain `claude-usage-rate` is run only
   to log the reading the pace will be measured from, and nothing is gated;
   while SINCE is under 30 minutes old, nothing is gated either.
3. `next`: the first ready action, or a stop when there is none.
4. Launch `claude -p --agent task-ROLE --output-format json`, with the prompt
   `Your directory: PATH` and nothing else, from the current directory.
5. Record the run, from the result event: its `session_id` is the agent, and
   what it was billed goes in `billed`.
6. Lint the tree. 7. Commit the run's directory. 8. Run the tree's tripwires.

Output is JSON lines. A turn that launched prints one line naming the run
(`ran`, `path`, `record`, `agent`, `minutes`, `tokens`, `dollars`,
`allowance`, `since`); pass its `since` as `--since` on the next call. Each
stop prints a line with `stop` (the reason) and the output that raised it:

  before a launch:  limit, allowance, nothing-ready, launch
  after a launch:   run-failed, lint, commit, tripwire

After a launch every step is still taken, so the run is recorded and committed
whatever it left; only then are the stops printed. Exit 0 if there was none,
else 1. Nothing is repaired, retried or reverted.
"""

from __future__ import annotations

import datetime
import json
import os
import re
import subprocess
from collections.abc import Mapping, Sequence
from pathlib import Path

import yaml

from . import derive, git, lint, tree
from .tree import Json

type Row = Mapping[str, object]

YOUNG = datetime.timedelta(minutes=30)
PROJECTED = re.compile(r"projected at reset:\s*([0-9.]+)%")


def now() -> datetime.datetime:
    return datetime.datetime.now().astimezone().replace(microsecond=0)


def run(*argv: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(argv, capture_output=True, text=True, check=False)


def output(done: subprocess.CompletedProcess[str]) -> Row:
    return {"exit": done.returncode, "stdout": done.stdout, "stderr": done.stderr}


def allowance(since: datetime.datetime | None) -> tuple[str, Row | None]:
    """How the allowance gate went ("logged", "young" or "under"), and a stop if it is over."""
    young = since is not None and now() - since < YOUNG
    try:
        done = run("claude-usage-rate", *(["--since", since.isoformat()] if since else []))
    except OSError as error:
        return ("young", None) if young else ("unread", {"stop": "allowance", "error": str(error)})
    if young:  # the run is for the sample it logs; no baseline yet is no reason to stop
        return "young", None
    if done.returncode != 0:
        return "unread", {"stop": "allowance", **output(done)}
    if since is None:
        return "logged", None
    projected = [float(match) for match in PROJECTED.findall(done.stdout)]
    if any(p > 100 for p in projected):
        return "over", {"stop": "allowance", "since": since.isoformat(), **output(done)}
    return "under", None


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


def write_run_record(directory: Path, record: Mapping[str, Json]) -> Path:
    """Write `record` as the next `run.ROLE.N.yaml` in `directory`; it must validate."""
    errors = [e.message for e in lint.validator("run").iter_errors(record)]
    assert not errors, (directory, errors)
    role = record["role"]
    n = 1
    while (directory / f"run.{role}.{n}.yaml").exists():
        n += 1
    path = directory / f"run.{role}.{n}.yaml"
    _ = path.write_text(yaml.safe_dump(dict(record), sort_keys=False))
    return path


def failure(done: subprocess.CompletedProcess[str], result: Mapping[str, Json]) -> Row | None:
    denials = result.get("permission_denials")
    if result.get("is_error") is True or done.returncode != 0 or denials:
        return {
            "stop": "run-failed",
            "exit": done.returncode,
            "is_error": result.get("is_error"),
            "permission_denials": denials,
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


def turn(root_arg: str, since: datetime.datetime | None) -> tuple[Sequence[Row], int]:
    """Take one turn on the tree at `root_arg`; return the lines to print and the exit status."""
    root = tree.load(Path(root_arg).resolve())

    def shown(path: Path) -> str:
        return os.path.normpath(os.path.join(root_arg, path.relative_to(root.path)))

    spend = derive.spend(root)
    if spend["remaining"] is None or spend["remaining"] <= 0:
        return [{"stop": "limit", **spend}], 1
    gate, stop = allowance(since)
    if stop:
        return [stop], 1
    ready = derive.next_actions(root)
    if not ready:
        return [{"stop": "nothing-ready"}], 1
    action, node = ready[0]
    role = derive.ROLE[action]
    path = shown(node.path)
    started = now()
    prompt = f"Your directory: {path}"
    argv = ["claude", "-p", "--agent", f"task-{role}", "--output-format", "json", prompt]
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
    record: Mapping[str, Json] = {
        "role": role,
        "agent": session if isinstance(session, str) and session else "unknown",
        "started": started.isoformat(),
        "ended": ended.isoformat(),
        "minutes": round((ended - started).total_seconds() / 60, 2),
        "tokens": sum(v for k, v in bill.items() if k != "dollars"),
        "billed": bill,
        "budget-minutes": derive.budget_minutes(question),
    }
    written = write_run_record(node.path, record)
    stops: list[Row] = []
    if failed := failure(done, result):
        stops.append(failed)
    problems = lint.lint(tree.load(root.path), git.toplevel(root.path))
    if problems:
        stops.append(
            {"stop": "lint", "problems": [{**p, "path": shown(p["path"])} for p in problems]}
        )
    if committed := commit(path, f"questions: {role} {path}"):
        stops.append(committed)
    wires = run("tripwires", str(Path(root_arg) / "tripwires.yaml"))
    if wires.returncode != 0:
        stops.append({"stop": "tripwire", **output(wires)})
    ran: Row = {
        "ran": role,
        "path": path,
        "record": shown(written),
        "agent": record["agent"],
        "minutes": record["minutes"],
        "tokens": record["tokens"],
        "dollars": bill["dollars"],
        "allowance": gate,
        "since": (since or started).isoformat(),
    }
    return [ran, *stops], 1 if stops else 0
