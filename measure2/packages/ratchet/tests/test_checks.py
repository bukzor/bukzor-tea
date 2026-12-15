"""`ratchet checks`: every check rerun as the driver reruns it, boxed."""

import json
from collections.abc import Mapping
from pathlib import Path

import pytest
from ratchet import cli
from record_trees import build, commit_all, holding

HOLDING = holding("q=x/a=y")


def ratchet(
    capsys: pytest.CaptureFixture[str], root: Path, *argv: str
) -> tuple[int, list[Mapping[str, object]]]:
    code = cli.main(["--root", str(root), *argv])
    lines = capsys.readouterr().out.splitlines()
    return code, [json.loads(line) for line in lines]


def record(tmp_path: Path, files: Mapping[str, object]) -> Path:
    """The tree of `files` at `tmp_path`, committed: what ratchet reads."""
    root = build(tmp_path, files)
    _ = commit_all(tmp_path, "tree")
    return root


def test_checks_exits_zero_when_every_check_agrees(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    code, lines = ratchet(capsys, record(tmp_path, HOLDING), "checks")
    assert (code, [line["exit"] for line in lines]) == (0, [0])


def test_checks_exits_one_when_a_holding_answer_fails_its_check(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = record(tmp_path, {**HOLDING, "q=x/a=y/check": "#!/bin/sh\nexit 3\n"})
    code, lines = ratchet(capsys, root, "checks")
    assert (code, [line["exit"] for line in lines]) == (1, [3])
