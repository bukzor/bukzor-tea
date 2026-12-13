"""Everything that runs another program: git, and each answer's `check`."""

from __future__ import annotations

import os
import subprocess
import time
from collections.abc import Sequence
from pathlib import Path
from typing import TypedDict

CHECK_SECONDS = 60


class CheckRun(TypedDict):
    exit: int | None
    seconds: float


def git(repo: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", "-C", str(repo), *args], capture_output=True, text=True, check=False
    )


def toplevel(path: Path) -> Path | None:
    """The root of the git work tree containing `path`, if any."""
    done = git(path, "rev-parse", "--show-toplevel")
    return Path(done.stdout.strip()) if done.returncode == 0 else None


def ignored(path: Path) -> frozenset[Path]:
    """The untracked files and directories beneath `path` that git ignores; none outside a work tree.

    A `path` that is itself ignored is listed whole (as `path`), not by its contents.
    """
    done = git(path, "ls-files", "--others", "--ignored", "--exclude-standard", "--directory", "-z")
    if done.returncode != 0:
        return frozenset()
    return frozenset(path / name for name in done.stdout.split("\0") if name)


def object_exists(repo: Path, commit: str, path: str) -> bool:
    return git(repo, "cat-file", "-e", f"{commit}:{path}").returncode == 0


def first_added(repo: Path, path: Path) -> str | None:
    """The oldest commit that added `path`, if git has one."""
    done = git(repo, "log", "--diff-filter=A", "--format=%H", "--", str(path))
    assert done.returncode == 0, done.stderr
    commits = done.stdout.split()
    return commits[-1] if commits else None


def changed_since(repo: Path, commit: str, paths: Sequence[Path]) -> Sequence[tuple[str, Path]]:
    """(commit, file) for each file under `paths` modified, deleted or renamed after `commit`.

    Additions do not count: a record added later was not changed, only written.
    """
    done = git(
        repo,
        "log",
        "--diff-filter=MDRT",
        "--no-renames",
        "--format=commit %H",
        "--name-only",
        f"{commit}..HEAD",
        "--",
        *map(str, paths),
    )
    assert done.returncode == 0, done.stderr
    changes: list[tuple[str, Path]] = []
    current = ""
    for line in done.stdout.splitlines():
        if line.startswith("commit "):
            current = line.removeprefix("commit ")
        elif line:
            changes.append((current, repo / line))
    return changes


def run_check(directory: Path) -> CheckRun:
    """Run `directory/check` from `directory`. A check that cannot run, or overruns, exits None."""
    check = directory / "check"
    if not os.access(check, os.X_OK):
        return {"exit": None, "seconds": 0.0}
    started = time.monotonic()
    try:
        done = subprocess.run(
            ["./check"], cwd=directory, capture_output=True, timeout=CHECK_SECONDS
        )
    except subprocess.TimeoutExpired:
        status = None
    else:
        status = done.returncode
    return {"exit": status, "seconds": round(time.monotonic() - started, 3)}
