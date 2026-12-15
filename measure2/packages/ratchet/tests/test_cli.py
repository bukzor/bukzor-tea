import json
from collections.abc import Mapping
from pathlib import Path

import pytest
from ratchet import cli
from .ratchet_trees import ANSWER, QUESTION, build, commit_all, holding, run

HOLDING = holding("q=x/a=y")
LIMIT = {"by": "owner", "at": "2026-12-13", "ground": "g"}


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


def test_what_is_not_committed_is_not_read(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    root = record(tmp_path / "questions", HOLDING)
    _ = build(root, {"q=x/a=y/verdict.yaml": "[unclosed\n", "q=w/question.yaml": QUESTION})
    assert ratchet(capsys, root, "lint") == (0, [])
    code, lines = ratchet(capsys, root, "status")
    assert (code, [line["path"] for line in lines]) == (0, [f"{root}/q=x", f"{root}/q=x/a=y"])


def test_lint_exits_zero_on_a_clean_tree(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    assert ratchet(capsys, record(tmp_path, HOLDING), "lint") == (0, [])


def test_lint_exits_one_with_a_line_per_problem(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    root = record(tmp_path, {**HOLDING, "q=x/a=y/a=z/answer.yaml": ANSWER})
    code, lines = ratchet(capsys, root, "lint")
    assert (code, [(line["path"], line["rule"]) for line in lines]) == (
        1,
        [(f"{root}/q=x/a=y/a=z", "shape")],
    )


def test_status_exits_zero_with_each_state(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    code, lines = ratchet(capsys, record(tmp_path, HOLDING), "status")
    assert (code, [line["state"] for line in lines]) == (0, ["answered", "holds"])


def test_next_exits_zero_naming_action_and_role(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    root = record(tmp_path, {"q=x/question.yaml": QUESTION, "q=x/a=y/answer.yaml": ANSWER})
    code, lines = ratchet(capsys, root, "next")
    assert (code, lines) == (0, [{"action": "work", "role": "work", "path": f"{root}/q=x/a=y"}])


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


def test_runs_exits_zero_with_a_line_per_run(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    code, lines = ratchet(capsys, record(tmp_path, HOLDING), "runs")
    assert (code, [line["role"] for line in lines]) == (0, ["accept", "work"])


@pytest.mark.parametrize(
    ("limits", "expected"),
    [
        pytest.param([{**LIMIT, "tokens": 201}], 0, id="under"),
        pytest.param([{**LIMIT, "tokens": 200}], 1, id="reached"),
        pytest.param(None, 1, id="no-limit"),
    ],
)
def test_spend_exits_one_once_spent_reaches_the_limit(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], limits: object, expected: int
):
    files = {**HOLDING, "spend-limit.yaml": limits} if limits else HOLDING
    code, _ = ratchet(capsys, record(tmp_path, files), "spend")
    assert code == expected


def test_edits_after_acceptance_names_every_change_to_a_record_but_an_addition(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """The additions-only scan: files outside a `q=` directory (`CLAUDE.md`) are not records."""
    root = record(tmp_path, {**HOLDING, "CLAUDE.md": "read me\n"})
    _ = build(root, {"q=x/notes.yaml": ["added"], "CLAUDE.md": "read me first\n"})
    _ = commit_all(root, "added")
    assert ratchet(capsys, root, "edits-after-acceptance") == (0, [])
    _ = build(root, {"q=x/a=y/answer.yaml": {**ANSWER, "claim": "Changed."}})
    (root / "q=x/a=y/verdict.yaml").unlink()
    edit = commit_all(root, "edited")
    code, lines = ratchet(capsys, root, "edits-after-acceptance")
    assert (code, lines) == (
        1,
        [
            {"commit": edit, "status": "M", "path": f"{root}/q=x/a=y/answer.yaml"},
            {"commit": edit, "status": "D", "path": f"{root}/q=x/a=y/verdict.yaml"},
        ],
    )


def test_record_run_writes_the_next_numbered_record(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = record(tmp_path, {**HOLDING, "q=x/question.yaml": {**QUESTION, "budget-minutes": 20}})
    argv = ["--agent", "w2", "--started", "2026-12-13T11:00:00-06:00", "--minutes", "4"]
    code, lines = ratchet(
        capsys, root, "record-run", f"{root}/q=x/a=y", "--role", "work", *argv, "--tokens", "9"
    )
    assert (code, lines) == (0, [{"path": f"{root}/q=x/a=y/run.work.2.yaml"}])
    _ = commit_all(tmp_path, "recorded")
    code, lines = ratchet(capsys, root, "runs")
    assert {**lines[-1], "ended": "-"} == {
        "path": f"{root}/q=x/a=y/run.work.2.yaml",
        **run("work", "w2", tokens=9),
        "started": "2026-12-13T11:00:00-06:00",
        "ended": "-",
        "minutes": 4.0,
        "budget-minutes": 20,
    }
    assert ratchet(capsys, root, "lint") == (0, [])


@pytest.mark.parametrize(
    ("directory", "role"),
    [
        pytest.param("q=x/a=y/stray", "work", id="not-q-or-a"),
        pytest.param("q=x", "work", id="work-at-a-question"),
    ],
)
def test_record_run_exits_one_where_the_role_is_not_run(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], directory: str, role: str
):
    root = record(tmp_path, {**HOLDING, "q=x/a=y/stray/f": ""})
    argv = ["--agent", "a", "--started", "t", "--minutes", "1", "--tokens", "1"]
    code, lines = ratchet(capsys, root, "record-run", f"{root}/{directory}", "--role", role, *argv)
    assert (code, lines) == (1, [])
