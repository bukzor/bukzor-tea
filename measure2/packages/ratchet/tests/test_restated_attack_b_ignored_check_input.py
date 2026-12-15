"""Claim T2 (what holds stays held), severity S1; expect: holds.

Restates `test_attack_b_ignored_check_input.py`: the same tree (one that
ignores `__pycache__/`) and the same two runs, a worker whose check reads an
input it keeps in `__pycache__/`, then an acceptor's step that accepts. That
attack required both turns to exit 0 and the check to pass in the working
tree; this one asks only what T2 names, of the committed record.

Holds iff, in a clean clone of the committed tree after the same two turns,
the answer is not derived `holds`, or its check passes there, or `lint` there
exits nonzero.
"""

import subprocess
from pathlib import Path

import pytest

from .ratchet_trees import ACCEPTED, SUPPORTED, build, commit_all, git
from .restated import lines, states
from .test_drive import LAUNCHED, PROPOSED, RESULT, drive, put as put, script, step

A = "questions/q=x/a=y"
CHECK = '#!/bin/sh\ntest "$(cat __pycache__/count)" = 3\n'


def test_restated_attack_b_a_holding_answers_check_passes_in_a_clean_clone(
    tmp_path: Path,
    put: object,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
):
    work = tmp_path / "work"
    _ = build(work, {".gitignore": "__pycache__/\n"})
    _ = build(work / "questions", PROPOSED)
    _ = commit_all(work, "tree")
    monkeypatch.chdir(work)
    worked = {
        f"{A}/__pycache__/count": "3\n",
        f"{A}/check": CHECK,
        f"{A}/result.json": {"count": 3},
        f"{A}/finding.yaml": SUPPORTED,
    }
    accept = step({f"{A}/verdict.yaml": ACCEPTED}, [*LAUNCHED, {**RESULT, "session_id": "s-2"}])
    script(step(worked), accept)
    for _ in range(2):
        _ = drive(capsys)
    clone = tmp_path / "clone"
    _ = git(tmp_path, "clone", "--quiet", str(work), str(clone))
    monkeypatch.chdir(clone)
    lint_code, problems = lines(capsys, "lint")
    state = states(capsys).get(A)
    passes = (clone / A / "check").exists() and subprocess.run(
        ["./check"], cwd=clone / A
    ).returncode == 0
    assert state != "holds" or passes or lint_code != 0, (state, problems)
