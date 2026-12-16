"""remind.py --started EPOCH --told MINUTES < HOOK-INPUT

The `PostToolUse` hook a boxed worker is given (`launch.bounds.reminders`): silent until the
minutes since EPOCH cross a level of the `minutes` row of `bounds.yaml` (fractions of MINUTES),
then one line, shown to the worker as the hook's additional context; each level once. It runs
inside the box on the system's Python, so it imports nothing of this workspace, and keeps what
it has said in the box's private /tmp, which ends with the box.

[!DRAFT] agent-authored 2026-12-16, unit 030 of the trust plan, vetoable.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from pathlib import Path

import yaml

TABLE = Path(__file__).with_name("bounds.yaml")


def minutes_row() -> dict[str, object]:
    for row in yaml.safe_load(TABLE.read_text()):
        if (row["resource"], row["scope"]) == ("minutes", "worker"):
            return row
    raise LookupError("no minutes row for a worker in bounds.yaml")


def crossed(used: float, told: float, levels: list[float]) -> float | None:
    """The highest of `levels` (fractions of `told`) that `used` has reached, or None."""
    reached = [level for level in levels if used >= level * told]
    return max(reached) if reached else None


def remind(started: float, told: float, session: str, now: float, said_dir: Path) -> str | None:
    """The line to show the worker now, or None: a level newly crossed since the last line."""
    row = minutes_row()
    used = (now - started) / 60
    levels = row["warn"]
    assert isinstance(levels, list)
    level = crossed(used, told, [float(str(x)) for x in levels])
    if level is None:
        return None
    said = said_dir / f"remind-{re.sub(r'[^A-Za-z0-9]', '-', session)}"
    before = float(said.read_text()) if said.exists() else -1.0
    if level <= before:
        return None
    _ = said.write_text(str(level))
    return str(row["say"]).format(used=used, told=told)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    _ = parser.add_argument("--started", type=float, required=True)
    _ = parser.add_argument("--told", type=float, required=True)
    args = parser.parse_args()
    hook = json.load(sys.stdin)
    session = str(hook.get("session_id") or "unknown")
    said_dir = Path(os.environ.get("TMPDIR") or "/tmp")
    line = remind(args.started, args.told, session, time.time(), said_dir)
    if line is not None:
        out = {"hookSpecificOutput": {"hookEventName": "PostToolUse", "additionalContext": line}}
        print(json.dumps(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
