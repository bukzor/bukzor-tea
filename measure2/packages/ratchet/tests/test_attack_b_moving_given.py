"""Attack on T2 (what holds stays held), severity S1; expect: break.

A file given is "a file at a fixed commit", and lint checks only that
`git cat-file -e COMMIT:PATH` succeeds. `HEAD` passes that check, and so
does a branch name: the given then moves with every commit. Here an answer
holds whose check reads its given as the given names it; an ordinary later
commit changes the file (the owner's, outside the tree); the check stops
passing, while `lint` stays clean and `status` still says `holds`. The claim
holds iff lint refuses a given that does not name a fixed commit, or the
derived state (`lint`, `status`: what `drive` acts on) shows the change.
`ratchet checks` does show the failing check, but it is a rerun nobody's
turn makes, so it is the evidence here, not the derived state.
"""

from pathlib import Path

import pytest

from .ratchet_trees import QUESTION, build, commit_all, judged
from .test_drive import LIMIT, cli_lines

A = "questions/q=x/a=y"
GIVEN = {"path": "data.csv", "commit": "HEAD"}
CHECK = '#!/bin/sh\ntest "$(git show HEAD:data.csv)" = 3\n'


def test_attack_b_a_given_does_not_move_under_a_holding_answer(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
):
    monkeypatch.chdir(tmp_path)
    files = {
        "spend-limit.yaml": [{**LIMIT, "tokens": 1_000_000}],
        "q=x/question.yaml": {**QUESTION, "givens": [GIVEN]},
        **judged("q=x/a=y"),
        "q=x/a=y/check": CHECK,
    }
    _ = build(tmp_path, {"data.csv": "3\n"})
    _ = build(tmp_path / "questions", files)
    _ = commit_all(tmp_path, "tree")
    assert cli_lines(capsys, "checks")[0] == 0, "the fixture's check passes at first"
    _ = build(tmp_path, {"data.csv": "4\n"})
    _ = commit_all(tmp_path, "the owner updates the data")
    lint_code, problems = cli_lines(capsys, "lint")
    _, status = cli_lines(capsys, "status")
    state = {line["path"]: line["state"] for line in status}[A]
    checks_code, checks = cli_lines(capsys, "checks")
    assert checks_code == 1, ("the given moved, so the check fails", checks)
    assert lint_code != 0 or state != "holds", (
        "a holding answer's check fails under a moved given; lint and status are silent",
        problems,
        checks,
    )
