"""`ratchet drive`, with a stand-in for `claude` on PATH.

PATH holds only the stand-in and the system's own directories, so no test can
reach a real `claude`.
"""

import json
import shutil
from collections.abc import Callable, Mapping
from pathlib import Path

import pytest
from ratchet import cli
from .ratchet_trees import ANSWER, QUESTION, build, commit_all, git

type Put = Callable[[str, str], None]

LIMIT = {"by": "owner", "at": "2026-12-13", "ground": "g"}
PROPOSED = {
    "spend-limit.yaml": [{**LIMIT, "tokens": 1_000_000}],
    "q=x/question.yaml": QUESTION,
    "q=x/a=y/answer.yaml": ANSWER,
}
USAGE = {"input_tokens": 2, "output_tokens": 30, "cache_read_input_tokens": 400}
RESULT = {
    "type": "result",
    "session_id": "s-1",
    "is_error": False,
    "permission_denials": [],
    "total_cost_usd": 0.25,
    "usage": {**USAGE, "cache_creation_input_tokens": 1000},
}
LAUNCHED = [{"type": "system", "subtype": "init", "session_id": "s-1"}]


@pytest.fixture
def put(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Put:
    """Install `put(name, body)`: a stand-in program `name` running the shell `body`."""
    bin = tmp_path / "bin"
    bin.mkdir()
    monkeypatch.setenv("PATH", f"{bin}:/usr/bin:/bin")
    monkeypatch.chdir(tmp_path)

    def put(name: str, body: str) -> None:
        path = bin / name
        _ = path.write_text(f"#!/bin/sh\n{body}\n")
        path.chmod(0o755)

    claude(put, [*LAUNCHED, RESULT])
    assert shutil.which("claude") == str(bin / "claude")
    return put


def claude(
    put: Put, events: object, extra: str = "", status: int = 0, resume: str = "exit 1"
) -> None:
    """A `claude` that logs its arguments, runs `extra`, prints `events`, and exits `status`.

    Called with `--resume`, it logs to `claude.resume.argv` and runs the shell `resume` instead.
    """
    out = json.dumps(events).replace("'", "'\\''")
    put(
        "claude",
        f"""if [ "$2" = --resume ]; then printf '%s\\n' "$@" > claude.resume.argv; {resume}; fi
printf '%s\\n' "$@" > claude.argv\n{extra}\necho '{out}'\nexit {status}""",
    )


def tree(tmp_path: Path, files: Mapping[str, object] = PROPOSED) -> Path:
    root = build(tmp_path / "questions", files)
    _ = commit_all(tmp_path, "tree")
    return root


def drive(capsys: pytest.CaptureFixture[str], *argv: str) -> tuple[int, list[dict[str, object]]]:
    code = cli.main(["drive", *argv])
    return code, [json.loads(line) for line in capsys.readouterr().out.splitlines()]


def cli_lines(
    capsys: pytest.CaptureFixture[str], *argv: str
) -> tuple[int, list[dict[str, object]]]:
    code = cli.main(["--root", "questions", *argv])
    return code, [json.loads(line) for line in capsys.readouterr().out.splitlines()]


def paths(problems: object) -> list[object]:
    """The `path` of each problem in a list of them, as a stop line or run record holds it."""
    assert isinstance(problems, list)
    return [p["path"] for p in problems]  # pyright: ignore[reportUnknownVariableType]


def committed(tmp_path: Path) -> list[str]:
    return git(tmp_path, "log", "--format=%s").splitlines()


def test_a_turn_launches_records_billed_totals_and_commits(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    code, lines = drive(capsys)
    record = "questions/q=x/a=y/run.work.1.yaml"
    assert (code, len(lines)) == (0, 1)
    assert {**lines[0], "minutes": "-"} == {
        **{"ran": "work", "path": "questions/q=x/a=y", "record": record, "agent": "s-1"},
        **{"minutes": "-", "tokens": 1432, "dollars": 0.25},
    }
    argv = (tmp_path / "claude.argv").read_text().splitlines()
    assert argv == [
        *("-p", "--agent", "task-work", "--output-format", "json"),
        "Your directory: questions/q=x/a=y",
    ]
    assert committed(tmp_path) == ["questions: work q=x/a=y", "tree"]
    assert git(tmp_path, "status", "--porcelain", "--", "questions") == ""
    _, lines = cli_lines(capsys, "runs")
    assert lines[-1]["billed"] == {
        **{"input-tokens": 2, "output-tokens": 30, "cache-read-input-tokens": 400},
        **{"cache-creation-input-tokens": 1000, "dollars": 0.25},
    }


def test_a_turn_runs_no_tripwire(tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]):
    """The register's `ratchet checks` ran every answer's check, which may write (a `cache/`)."""
    _ = tree(tmp_path)
    put("tripwires", "mkdir questions/q=x/a=y/cache; exit 1")
    code, lines = drive(capsys)
    assert (code, len(lines)) == (0, 1)
    assert not (tmp_path / "questions/q=x/a=y/cache").exists()


def test_the_commit_subject_names_the_tree(tmp_path: Path, put: Put):
    _ = build(tmp_path / "trials", PROPOSED)
    _ = commit_all(tmp_path, "tree")
    assert cli.main(["--root", "trials", "drive"]) == 0
    assert committed(tmp_path)[0] == "trials: work q=x/a=y"


def test_a_spent_limit_stops_before_a_launch(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path, {**PROPOSED, "spend-limit.yaml": [{**LIMIT, "dollars": 0}]})
    code, lines = drive(capsys)
    assert (code, [line["stop"] for line in lines]) == (1, ["limit"])
    assert lines[0]["unit"] == "dollars"
    assert not (tmp_path / "claude.argv").exists()


def test_since_is_rejected(tmp_path: Path, put: Put):
    _ = tree(tmp_path)
    with pytest.raises(SystemExit):
        _ = cli.main(["drive", "--since", "2026-12-13T00:00:00+00:00"])
    assert not (tmp_path / "claude.argv").exists()


def test_nothing_ready_stops(tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]):
    _ = tree(tmp_path, {"spend-limit.yaml": PROPOSED["spend-limit.yaml"]})
    assert drive(capsys) == (1, [{"stop": "nothing-ready"}])


def test_a_launch_that_never_started_stops_and_records_nothing(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    put("claude", "echo 'error: no such agent' >&2; exit 1")
    code, lines = drive(capsys)
    assert (code, [(line["stop"], line["recorded"]) for line in lines]) == (1, [("launch", False)])
    assert committed(tmp_path) == ["tree"]


@pytest.mark.parametrize(
    ("result", "status"),
    [
        pytest.param({**RESULT, "is_error": True}, 0, id="is-error"),
        pytest.param(RESULT, 1, id="exit"),
    ],
)
def test_a_failed_run_is_still_recorded_and_committed_then_stops(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str], result: object, status: int
):
    _ = tree(tmp_path)
    claude(put, [*LAUNCHED, result], status=status)
    code, lines = drive(capsys)
    assert (code, [line.get("stop") for line in lines]) == (1, [None, "run-failed"])
    assert committed(tmp_path)[0] == "questions: work q=x/a=y"


def test_a_run_with_a_permission_denial_and_clean_records_goes_on(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    claude(put, [*LAUNCHED, {**RESULT, "permission_denials": [{"tool_name": "Bash"}]}])
    code, lines = drive(capsys)
    assert (code, len(lines)) == (0, 1)
    assert committed(tmp_path)[0] == "questions: work q=x/a=y"


def test_a_directory_a_run_leaves_beside_its_records_is_committed_with_them(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    claude(
        put,
        [*LAUNCHED, RESULT],
        extra="mkdir questions/q=x/a=y/cache; : > questions/q=x/a=y/cache/f",
    )
    code, lines = drive(capsys)
    assert (code, len(lines)) == (0, 1)
    assert git(tmp_path, "status", "--porcelain", "--", "questions") == ""


BAD = "questions/q=x/a=y/run.propose.9.yaml"
RESUMED = {**RESULT, "total_cost_usd": 0.5, "usage": {"input_tokens": 1}}


def test_a_lint_error_the_resume_fixes_goes_on_as_a_clean_turn(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    fix = f"rm {BAD}; echo '{json.dumps([RESUMED])}'; exit 0"
    claude(put, [*LAUNCHED, RESULT], extra=f"echo x > {BAD}", resume=fix)
    code, lines = drive(capsys)
    assert (code, len(lines)) == (0, 1)
    assert (lines[0]["tokens"], lines[0]["dollars"]) == (1433, 0.75)
    resumed = (tmp_path / "claude.resume.argv").read_text().splitlines()
    assert resumed[:5] == ["-p", "--resume", "s-1", "--output-format", "json"]
    assert BAD in "\n".join(resumed[5:])
    assert committed(tmp_path)[0] == "questions: work q=x/a=y"
    _, lines = cli_lines(capsys, "runs")
    assert (lines[-1]["resumed"], lines[-1]["tokens"]) == (True, 1433)
    assert lines[-1]["billed"]["dollars"] == 0.75  # pyright: ignore[reportIndexIssue]
    assert paths(lines[-1]["resumed-for"]) == [BAD]


def test_a_lint_error_the_resume_leaves_stops_uncommitted(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    claude(put, [*LAUNCHED, RESULT], extra=f"echo x > {BAD}")
    code, lines = drive(capsys)
    assert (code, [line.get("stop") for line in lines]) == (1, [None, "lint"])
    assert (tmp_path / "claude.resume.argv").exists()
    assert committed(tmp_path) == ["tree"]
    _, lines = cli_lines(capsys, "runs")
    assert lines[-1]["resumed"] is True


def test_a_failed_resume_stops_on_lint_even_if_the_tree_is_clean(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    claude(put, [*LAUNCHED, RESULT], extra=f"echo x > {BAD}", resume=f"rm {BAD}; exit 1")
    code, lines = drive(capsys)
    assert (code, [line.get("stop") for line in lines]) == (1, [None, "lint"])
    assert (lines[1]["own"], lines[1]["elsewhere"]) == ([], [])
    assert lines[1]["resume-failed"]["exit"] == 1  # pyright: ignore[reportIndexIssue]
    assert committed(tmp_path) == ["tree"]


ELSEWHERE = "questions/q=x/notes.yaml"


def test_a_lint_error_outside_the_runs_directory_stops_without_a_resume(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    claude(put, [*LAUNCHED, RESULT], extra=f"echo '[unclosed' > {ELSEWHERE}")
    code, lines = drive(capsys)
    assert (code, [line.get("stop") for line in lines]) == (1, [None, "lint"])
    assert lines[1]["own"] == []
    assert paths(lines[1]["elsewhere"]) == [ELSEWHERE]
    assert not (tmp_path / "claude.resume.argv").exists()
    assert committed(tmp_path) == ["tree"]


def test_a_tree_that_fails_lint_stops_before_a_launch(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path, {**PROPOSED, "q=x/notes.yaml": "[unclosed\n"})
    code, lines = drive(capsys)
    assert (code, [line.get("stop") for line in lines]) == (1, ["lint"])
    assert paths(lines[0]["elsewhere"]) == [ELSEWHERE]
    assert not (tmp_path / "claude.argv").exists()


def test_records_an_earlier_turn_left_are_committed_before_a_launch(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = build(tree(tmp_path), {"q=x/notes.yaml": ["noticed"]})
    code, _ = drive(capsys)
    assert code == 0
    assert committed(tmp_path) == [
        "questions: work q=x/a=y",
        "questions: commit what an earlier turn left",
        "tree",
    ]
    assert git(tmp_path, "status", "--porcelain", "--", "questions") == ""
