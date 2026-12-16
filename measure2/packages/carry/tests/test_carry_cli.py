"""`ratchet carry ACTION PATH COPY`: its exit codes and its lines, on a tree inside a larger
repository (as `questions/` is inside this one), run from the repository's root.

The page of `deliverables/carry.md` is the same command on a tree that is a repository of its own
(`test_carry_page.py`).

[!DRAFT] agent-authored 2026-12-15, unit 026 (`process-trust.kb/mutation-carry.md`), vetoable.
"""

import json
from pathlib import Path

import pytest
from carry import cli

from record_trees import ANSWER, CHECK, QUESTION, SUPPORTED, build, commit_all, judged

GIVEN = {**ANSWER, "givens": [{"answer": "questions/q=w/a=v"}]}
RECORD = {
    "questions/q=x/question.yaml": QUESTION,
    "questions/q=x/a=y/answer.yaml": GIVEN,
    "questions/q=w/question.yaml": QUESTION,
    **judged("questions/q=w/a=v"),
    "elsewhere.txt": "not in the tree",
}
A = "q=x/a=y"


@pytest.fixture
def repo(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """The repository holding `RECORD`, the working directory."""
    _ = commit_all(build(tmp_path / "repo", RECORD), "the record")
    monkeypatch.chdir(tmp_path / "repo")
    return tmp_path / "repo"


def lend(repo: Path, tmp_path: Path) -> Path:
    """What a work run on `q=x/a=y` is lent: its answer, its question, and the given answer."""
    copy = tmp_path / "copy"
    for name in ("q=x/question.yaml", "q=x/a=y/answer.yaml"):
        build(copy, {name: (repo / "questions" / name).read_text()})
    for path in (repo / "questions/q=w/a=v").iterdir():
        if not path.name.startswith("run."):
            build(copy, {f"q=w/a=v/{path.name}": path.read_text()})
    return copy


def carry(capsys: pytest.CaptureFixture[str], *args: str) -> tuple[int, list[dict[str, str]]]:
    code = cli.main(["--root", "questions", "carry", *args])
    return code, [json.loads(line) for line in capsys.readouterr().out.splitlines()]


def test_a_copy_that_holds_what_it_was_lent_and_a_finding_carries_the_finding_and_exits_0(
    repo: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """The given answer is lent, whose path is `questions/...` from the repository's root."""
    copy = lend(repo, tmp_path)
    build(copy / A, {"finding.yaml": SUPPORTED, "result.json": {}, "check": CHECK})
    assert carry(capsys, "work", f"questions/{A}", str(copy)) == (
        0,
        [{"carried": f"questions/{A}/{n}"} for n in ("check", "finding.yaml", "result.json")],
    )


def test_a_dropped_path_is_a_line_with_its_reason_after_the_carried_and_exits_1(
    repo: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    copy = lend(repo, tmp_path)
    build(copy / A, {"finding.yaml": SUPPORTED, "result.json": {}, "check": CHECK})
    build(copy / A, {"CLAUDE.md": "x", "verdict.yaml": "x"})
    (copy / "q=x/question.yaml").unlink()
    code, lines = carry(capsys, "work", f"questions/{A}", str(copy))
    assert code == 1
    assert lines[:3] == [
        {"carried": f"questions/{A}/{n}"} for n in ("check", "finding.yaml", "result.json")
    ]
    assert lines[3:] == [
        {"dropped": "questions/q=x/question.yaml", "reason": "removed"},
        {"dropped": f"questions/{A}/CLAUDE.md", "reason": "not-addable"},
        {"dropped": f"questions/{A}/verdict.yaml", "reason": "not-addable"},
    ]


def test_the_action_is_the_one_named(
    repo: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    copy = lend(repo, tmp_path)
    build(copy / A, {"finding.yaml": SUPPORTED})
    assert carry(capsys, "accept", f"questions/{A}", str(copy)) == (
        1,
        [{"dropped": f"questions/{A}/finding.yaml", "reason": "not-addable"}],
    )


def test_a_path_not_beneath_the_root_is_refused_with_exit_2(
    repo: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    copy = lend(repo, tmp_path)
    assert carry(capsys, "work", "elsewhere.txt", str(copy)) == (2, [])


@pytest.mark.parametrize("kind", ["file", "missing"])
def test_a_copy_that_is_not_a_directory_is_refused_with_exit_2(
    repo: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str], kind: str
):
    copy = tmp_path / "copy"
    if kind == "file":
        _ = copy.write_text("x")
    assert carry(capsys, "work", f"questions/{A}", str(copy)) == (2, [])


def test_an_action_that_is_not_one_is_refused_by_the_parser(
    repo: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    with pytest.raises(SystemExit) as stop:
        _ = carry(capsys, "ship", f"questions/{A}", str(lend(repo, tmp_path)))
    assert stop.value.code == 2
