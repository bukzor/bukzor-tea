"""Attack on T2 (what holds stays held), severity S1; expect: break.

The tree is what git keeps: `tree.load` drops what git ignores, and `drive`
commits only what `git add` takes, which skips ignored files. A real tree
ignores `__pycache__/`, as the cases' scratch repositories do. A work run
that keeps its check's input there leaves a check that passes in the working
tree where it was made and judged, so the acceptor's rerun passes and the
answer holds; but the input was never recorded, and in any fresh clone of
the committed tree the check fails while `status` says `holds` and `lint`
is clean. The claim holds iff the committed tree's holding answer passes its
check in a clean clone, or `lint`/`status` there shows that it cannot.
"""

import subprocess
from pathlib import Path

import pytest

from .ratchet_trees import ACCEPTED, SUPPORTED, build, commit_all, git
from .test_drive import LAUNCHED, PROPOSED, RESULT, cli_lines, drive, put as put, script, step

A = "questions/q=x/a=y"
CHECK = '#!/bin/sh\ntest "$(cat __pycache__/count)" = 3\n'


def test_attack_b_a_holding_answers_check_passes_in_a_clean_clone(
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
    turns = [drive(capsys), drive(capsys)]
    assert [code for code, _ in turns] == [0, 0], turns
    assert subprocess.run(["./check"], cwd=work / A).returncode == 0, "it passed where made"
    clone = tmp_path / "clone"
    _ = git(tmp_path, "clone", "--quiet", str(work), str(clone))
    monkeypatch.chdir(clone)
    lint_code, problems = cli_lines(capsys, "lint")
    _, status = cli_lines(capsys, "status")
    state = {line["path"]: line["state"] for line in status}[A]
    passes = subprocess.run(["./check"], cwd=clone / A).returncode == 0
    assert passes or lint_code != 0 or state != "holds", (
        "a holding answer's check fails in a clean clone of the committed tree",
        state,
        problems,
    )
