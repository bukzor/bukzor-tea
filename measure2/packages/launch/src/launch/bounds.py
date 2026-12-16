"""The table of bounds (`bounds.yaml`, beside this file), and what reads it: the kill, the cap,
the reminders a boxed worker is given, and the guard on what the machine has left.

[!DRAFT] agent-authored 2026-12-16, unit 030 of the trust plan, vetoable.

The guard runs before anything is launched (`unit`, `ratchet drive`, `cases`). Each row of
scope `machine` whose reader applies here is read; below its `stop-below` the launch is
refused, below its `warn-below` it warns, the numbers said either way. Each warning or refusal,
and each drive refused as `locked`, is a line of the held-back record (`held_back`), which the
process's tripwires count.
"""

from __future__ import annotations

import datetime
import json
import os
import re
import subprocess
import sys
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Literal

import yaml
from box import boxed

TABLE = Path(__file__).with_name("bounds.yaml")
# Where `bin/boxed` shows the hook and the table, read-only, inside every box.
REMIND = Path.home() / ".claude/boxed/remind.py"
# The interpreter the hook runs on, inside the box: the system's, which has PyYAML.
HOOK_PYTHON = "/usr/bin/python3"

type Row = Mapping[str, object]
type Level = Literal["ok", "warn", "stop"]


def rows() -> Sequence[Row]:
    loaded: object = yaml.safe_load(TABLE.read_text())
    assert isinstance(loaded, list), TABLE
    return [
        r for r in loaded if isinstance(r, Mapping)
    ]  # pyright: ignore[reportUnknownVariableType]


def row(resource: str, scope: str) -> Row:
    """The one row of `resource` at `scope`."""
    (found,) = [r for r in rows() if (r["resource"], r["scope"]) == (resource, scope)]
    return found


def stop(resource: str) -> float:
    """What a worker is stopped at in `resource`, as a multiple of what it is told."""
    value = row(resource, "worker")["stop"]
    assert isinstance(value, (int, float)), value
    return float(value)


def reminders(told_minutes: float, started: float) -> list[str]:
    """`claude`'s arguments that give a boxed worker the hook: after each tool call it is told,
    once per level of `bounds.yaml` crossed, how many of its `told_minutes` are used since
    `started` (seconds since the epoch). The box clears the environment, so both are in the
    command itself; the hook and the table are bound read-only into every box at `REMIND` (`bin/boxed`).
    """
    hook = f"{HOOK_PYTHON} -I {REMIND} --started {started:.3f} --told {told_minutes:g}"
    settings = {
        "hooks": {
            "PostToolUse": [{"matcher": "*", "hooks": [{"type": "command", "command": hook}]}]
        }
    }
    return ["--settings", json.dumps(settings)]


# --- the machine --------------------------------------------------------------------------------


def run(*argv: str) -> str | None:
    """What `argv` prints, or None if it cannot run or fails."""
    try:
        done = subprocess.run(argv, capture_output=True, text=True, check=False, timeout=30)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return done.stdout if done.returncode == 0 else None


def btrfs_metadata(path: Path) -> int | None:
    """Metadata bytes left to the filesystem at `path`, if it is btrfs: allocated and unused,
    less the global reserve, plus unallocated space over the metadata ratio. None elsewhere."""
    if (run("stat", "-f", "-c", "%T", str(path)) or "").strip() != "btrfs":
        return None
    usage = run("btrfs", "filesystem", "usage", "-b", str(path))
    return None if usage is None else metadata_left(usage)


def metadata_left(usage: str) -> int | None:
    """`btrfs_metadata` of what `btrfs filesystem usage -b` printed; None if it lacks a figure."""

    def figure(pattern: str) -> float | None:
        found = re.search(pattern, usage)
        return float(found.group(1)) if found else None

    unallocated = figure(r"Device unallocated:\s+(\d+)")
    ratio = figure(r"Metadata ratio:\s+([\d.]+)")
    reserve = figure(r"Global reserve:\s+(\d+)")
    size = figure(r"Metadata,[^:]*: Size:(\d+)")
    used = figure(r"Metadata,[^:]*: Size:\d+, Used:(\d+)")
    if None in (unallocated, ratio, reserve, size, used):
        return None
    assert unallocated is not None and ratio and reserve is not None and size and used is not None
    return int(size - used - reserve + unallocated / ratio)


def statvfs_bytes(path: Path) -> int | None:
    found = os.statvfs(path)
    return found.f_bavail * found.f_frsize


def statvfs_entries(path: Path) -> int | None:
    found = os.statvfs(path)
    return found.f_favail if found.f_files else None


type Reader = Callable[[Path], int | None]
READERS: dict[str, Reader] = {
    "btrfs-metadata": btrfs_metadata,
    "statvfs-bytes": statvfs_bytes,
    "statvfs-entries": statvfs_entries,
}


@dataclass(frozen=True)
class Reading:
    resource: str
    left: int
    warn_below: int
    stop_below: int

    @property
    def level(self) -> Level:
        return (
            "stop"
            if self.left < self.stop_below
            else "warn" if self.left < self.warn_below else "ok"
        )

    def line(self) -> str:
        gib = 1024**3
        unit, scale = ("GiB", gib) if self.resource != "free-entries" else ("entries", 1)
        return (
            f"{self.resource}: {self.left / scale:.2f} {unit} left; a warning below"
            f" {self.warn_below / scale:.2f}, a refusal below {self.stop_below / scale:.2f}"
        )


def readings(path: Path, readers: Mapping[str, Reader] = READERS) -> list[Reading]:
    """Each machine row whose reader applies to the filesystem at `path`, read."""
    found: list[Reading] = []
    for r in rows():
        if r["scope"] != "machine":
            continue
        left = readers[str(r["read"])](path)
        if left is not None:
            warn, stop_ = r["warn-below"], r["stop-below"]
            assert isinstance(warn, int) and isinstance(stop_, int), r
            found.append(Reading(str(r["resource"]), left, warn, stop_))
    return found


def level(found: Sequence[Reading]) -> Level:
    levels = {r.level for r in found}
    return "stop" if "stop" in levels else "warn" if "warn" in levels else "ok"


def held_back_record() -> Path:
    """Where each launch warned or refused for what the machine has left, and each drive refused
    as `locked`, is kept: one JSON line each, beside the transcripts (`box.boxed.home`)."""
    return boxed.home() / "held-back.jsonl"


def held_back(by: str, event: str, fields: Mapping[str, object]) -> None:
    """Append a line to the held-back record: who (`by`), what (`event`) and its numbers."""
    record = held_back_record()
    record.parent.mkdir(parents=True, exist_ok=True)
    at = datetime.datetime.now().astimezone().replace(microsecond=0).isoformat()
    with record.open("a") as out:
        _ = out.write(json.dumps({"at": at, "by": by, "event": event, **fields}) + "\n")


def guard(
    by: str, path: Path, readers: Mapping[str, Reader] = READERS
) -> tuple[Level, dict[str, object]]:
    """Read what the machine has left where `path` is, before `by` launches anything: on stderr
    a line per row below its warning, and in the held-back record a line if any is. The worst
    level (`stop`: the launch must not start) and the numbers of the rows below a level."""
    found = readings(path, readers)
    worst = level(found)
    low = [r for r in found if r.level != "ok"]
    numbers: dict[str, object] = {
        r.resource: {"left": r.left, "warn-below": r.warn_below, "stop-below": r.stop_below}
        for r in low
    }
    for r in low:
        print(f"{by}: {r.level}: {r.line()}", file=sys.stderr)
    if low:
        held_back(by, "machine-refused" if worst == "stop" else "machine-warned", numbers)
    return worst, numbers
