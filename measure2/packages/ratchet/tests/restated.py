"""Shared by the restated attacks (`test_restated_*.py`): what the committed record and the
derived state say, read without regard to how the process kept a claim.

[!DRAFT] agent-authored 2026-12-15, unit 015 of the trust plan, vetoable.
"""

from __future__ import annotations

import json
from collections.abc import Mapping, Sequence
from pathlib import Path

import pytest
from ratchet import cli

from .ratchet_trees import git
from .test_drive import log


def lines(capsys: pytest.CaptureFixture[str], command: str) -> tuple[int, list[dict[str, object]]]:
    """`ratchet --root questions COMMAND`: its exit status and its JSON lines."""
    _ = capsys.readouterr()
    code = cli.main(["--root", "questions", command])
    return code, [json.loads(line) for line in capsys.readouterr().out.splitlines()]


def states(capsys: pytest.CaptureFixture[str]) -> Mapping[str, object]:
    """Each node's path -> state, as `status` gives it."""
    return {str(line["path"]): line["state"] for line in lines(capsys, "status")[1]}


def head(repo: Path) -> str:
    return git(repo, "rev-parse", "HEAD")


def committed(repo: Path, commit: str, path: str) -> str:
    """Every file the commit holds at or under `path`, with its blob: `git ls-tree -r`."""
    return git(repo, "ls-tree", "-r", commit, "--", path)


def kept(repo: Path, base: str, path: str) -> bool:
    """Whether `HEAD` holds at or under `path` exactly what `base` held."""
    return committed(repo, base, path) == committed(repo, head(repo), path)


def launches() -> int:
    """How many times the stand-in `claude` was called, runs and resumes alike."""
    calls = log() / "claude.calls"
    return int(calls.read_text()) if calls.exists() else 0


def codes(turns: Sequence[tuple[int, object]]) -> list[int]:
    return [code for code, _ in turns]
