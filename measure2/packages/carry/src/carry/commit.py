"""Committing what is carried: each file laid out in the working tree and staged on its own, so
one that is refused is dropped alone, and the commit made of named paths only.

Paths are given to git as `shown` shows them: from where the tree was named, which is where
git runs.
"""

from __future__ import annotations

import subprocess
from collections.abc import Callable, Mapping, Sequence
from pathlib import Path

from record import tree
from record.tree import File

type Row = Mapping[str, object]
type Show = Callable[[Path], str]


def run(*argv: str) -> subprocess.CompletedProcess[str]:
    """Run `argv` to its end, its output captured; stdin is empty."""
    return subprocess.run(
        argv, stdin=subprocess.DEVNULL, capture_output=True, text=True, check=False
    )


def commit(paths: Sequence[str], message: str) -> Row | None:
    """Commit only `paths`, over any ignore rule, whatever else is staged; a stop if git refuses."""
    for argv in (
        ["git", "add", "--force", "--", *paths],
        ["git", "commit", "--quiet", "-m", message, "--", *paths],
    ):
        done = run(*argv)
        if done.returncode != 0:
            output = {"exit": done.returncode, "stdout": done.stdout, "stderr": done.stderr}
            return {"stop": "commit", "command": argv, **output}
    return None


def stage(root: Path, shown: Show, files: Mapping[str, File]) -> tuple[list[str], list[str]]:
    """Lay each of `files` out in the working tree and stage it over any ignore rule, one path
    at a time: the names staged, and those the working tree or git refused, taken out again."""
    kept: list[str] = []
    refused: list[str] = []
    for name, file in files.items():
        try:
            tree.write_files(root, {name: file})
        except OSError:
            refused.append(name)
            continue
        if run("git", "add", "--force", "--", shown(root / name)).returncode == 0:
            kept.append(name)
        else:
            unstage(root, shown, [name])
            refused.append(name)
    return kept, refused


def unstage(root: Path, shown: Show, names: Sequence[str]) -> None:
    """Unstage `names` and remove them from the working tree, where `stage` laid them out."""
    paths = [shown(root / n) for n in names]
    _ = run("git", "rm", "--cached", "--quiet", "--ignore-unmatch", "--", *paths)
    for name in names:
        (root / name).unlink(missing_ok=True)
