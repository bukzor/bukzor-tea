"""`ratchet drive`, with stand-ins for `claude`, `claude-usage-rate` and `tripwires` on PATH.

PATH holds only the stand-ins and the system's own directories, so no test can
reach a real `claude`.
"""

import datetime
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
    "tripwires.yaml": "[]\n",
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

    put("claude-usage-rate", 'echo "  projected at reset:      50.0% ±3.6"')
    put("tripwires", "exit 0")
    claude(put, [*LAUNCHED, RESULT])
    assert shutil.which("claude") == str(bin / "claude")
    return put


def claude(put: Put, events: object, extra: str = "", status: int = 0) -> None:
    """A `claude` that logs its arguments, runs `extra`, prints `events`, and exits `status`."""
    out = json.dumps(events).replace("'", "'\\''")
    put("claude", f"printf '%s\\n' \"$@\" > claude.argv\n{extra}\necho '{out}'\nexit {status}")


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


def ago(minutes: int) -> str:
    moment = datetime.datetime.now().astimezone() - datetime.timedelta(minutes=minutes)
    return moment.isoformat(timespec="seconds")


def committed(tmp_path: Path) -> list[str]:
    return git(tmp_path, "log", "--format=%s").splitlines()


def test_a_turn_launches_records_billed_totals_and_commits(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    code, lines = drive(capsys)
    record = "questions/q=x/a=y/run.work.1.yaml"
    assert (code, len(lines)) == (0, 1)
    assert {**lines[0], "minutes": "-", "since": "-"} == {
        **{"ran": "work", "path": "questions/q=x/a=y", "record": record, "agent": "s-1"},
        **{"minutes": "-", "tokens": 1432, "dollars": 0.25, "allowance": "logged", "since": "-"},
    }
    argv = (tmp_path / "claude.argv").read_text().splitlines()
    assert argv == [
        *("-p", "--agent", "task-work", "--output-format", "json"),
        "Your directory: questions/q=x/a=y",
    ]
    assert committed(tmp_path) == ["questions: work questions/q=x/a=y", "tree"]
    assert git(tmp_path, "status", "--porcelain", "--", "questions") == ""
    _, lines = cli_lines(capsys, "runs")
    assert lines[-1]["billed"] == {
        **{"input-tokens": 2, "output-tokens": 30, "cache-read-input-tokens": 400},
        **{"cache-creation-input-tokens": 1000, "dollars": 0.25},
    }


def test_a_spent_limit_stops_before_a_launch(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path, {**PROPOSED, "spend-limit.yaml": [{**LIMIT, "dollars": 0}]})
    code, lines = drive(capsys)
    assert (code, [line["stop"] for line in lines]) == (1, ["limit"])
    assert lines[0]["unit"] == "dollars"
    assert not (tmp_path / "claude.argv").exists()


@pytest.mark.parametrize(
    ("since", "expected"),
    [
        pytest.param(60, ["allowance"], id="over"),
        pytest.param(10, [], id="young"),
    ],
)
def test_an_allowance_projected_over_stops_once_since_is_30_minutes_old(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str], since: int, expected: list[str]
):
    _ = tree(tmp_path)
    put("claude-usage-rate", 'echo "  projected at reset:     164.0% ±3.6"')
    code, lines = drive(capsys, "--since", ago(since))
    assert (code, [line["stop"] for line in lines if "stop" in line]) == (
        int(bool(expected)),
        expected,
    )
    assert (tmp_path / "claude.argv").exists() != bool(expected)


def test_a_young_since_launches_though_the_usage_rate_has_no_baseline(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    put("claude-usage-rate", 'echo "no reading recorded" >&2\nexit 1')
    code, lines = drive(capsys, "--since", ago(1))
    assert (code, lines[0]["allowance"]) == (0, "young")
    assert (tmp_path / "claude.argv").exists()


def test_a_failing_usage_rate_stops_once_since_is_30_minutes_old(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    put("claude-usage-rate", "exit 1")
    code, lines = drive(capsys, "--since", ago(60))
    assert (code, [line["stop"] for line in lines]) == (1, ["allowance"])
    assert not (tmp_path / "claude.argv").exists()


def test_an_allowance_under_100_percent_lets_the_turn_go_on(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    since = ago(60)
    code, lines = drive(capsys, "--since", since)
    assert (code, lines[0]["allowance"], lines[0]["since"]) == (0, "under", since)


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
        pytest.param({**RESULT, "permission_denials": [{"tool_name": "Write"}]}, 0, id="denied"),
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
    assert committed(tmp_path)[0] == "questions: work questions/q=x/a=y"


def test_a_lint_error_and_a_fired_tripwire_each_stop_after_the_commit(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    claude(put, [*LAUNCHED, RESULT], extra="echo x > questions/q=x/a=y/stray.txt")
    put("tripwires", "echo '{\"fired\": true}'; exit 1")
    code, lines = drive(capsys)
    assert (code, [line.get("stop") for line in lines]) == (1, [None, "lint", "tripwire"])
    assert lines[2]["stdout"] == '{"fired": true}\n'
    tracked = git(tmp_path, "ls-files", "questions/q=x/a=y")
    assert "questions/q=x/a=y/stray.txt" in tracked.splitlines()
