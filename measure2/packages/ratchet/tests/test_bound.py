"""A run is killed at twice its told budget, capped at the limit's remainder, and always billed
(`KILL_AND_CAP`, `problem-solving-process.kb/design.kb/architecture.kb/
how-a-run-is-held-to-its-bound/killed-at-twice-capped-at-what-remains.md`).

The scripted `claude` sleeps, crashes, prints a result that says the cap stopped it, and
writes transcripts as a boxed run does. `claude-tokens` and `claude-tokens-cost` are stand-ins
that read a transcript of one TSV row per line, and charge 0.1 a row, `nan` for the model
`unknown`; their plumbing is the real one's: a directory of run directories, then the rows.
"""

import sys
import time
from pathlib import Path

import pytest
from ratchet import drive as drive_module

from .ratchet_trees import ANSWER, QUESTION, run
from .test_drive import (
    COLON,
    BLOCK,
    LAUNCHED,
    LIMIT,
    NOTES,
    PROPOSED,
    RESULT,
    Put,
    argv,
    cli_lines,
    committed,
    drive,
    resume,
    script,
    step,
    tree,
)
from .test_drive import put as put  # the fixture

DOLLARS = {**PROPOSED, "spend-limit.yaml": [{**LIMIT, "dollars": 1.0}]}
ROWS = "input cache_create cache_read output model\n".replace(" ", "\t")
TRANSCRIPT = ROWS + "1\t2\t3\t4\tsonnet\n5\t6\t7\t8\tsonnet\n"
CAPPED = {**RESULT, "is_error": True, "subtype": "error_max_budget_usd", "total_cost_usd": 0.4}
SHORT = {**QUESTION, "budget-minutes": 0.01}  # a bound of 1.2 s
TOKENS = """\
import sys
from pathlib import Path

rows = [r for f in sorted(Path(sys.argv[1]).glob("*/*.jsonl")) for r in f.read_text().splitlines()]
print("\\n".join(rows))
"""
COST = """\
import sys

lines = sys.stdin.read().splitlines()
print(lines[0] + "\\tcost_usd")
for line in lines[1:]:
    print(line + "\\t" + ("nan" if line.endswith("unknown") else "0.100000"))
"""


@pytest.fixture
def priced(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    tools = tmp_path / "tools"
    tools.mkdir()
    for name, body, attr in (
        ("tokens", TOKENS, "CLAUDE_TOKENS"),
        ("cost", COST, "CLAUDE_TOKENS_COST"),
    ):
        _ = (tools / name).write_text(f"#!{sys.executable}\n{body}")
        (tools / name).chmod(0o755)
        monkeypatch.setattr(drive_module, attr, str(tools / name))


def last_run(capsys: pytest.CaptureFixture[str]) -> dict[str, object]:
    return cli_lines(capsys, "runs")[1][-1]


def minutes(record: dict[str, object]) -> bool:
    """Whether the record's minutes are within twice the bound's `SHORT` budget."""
    value = record["minutes"]
    return isinstance(value, float) and value <= 2 * 0.01


def cap_of(n: int) -> str | None:
    """The `--max-budget-usd` of the `n`th launch of `claude`, if it had one."""
    launched = argv(n)
    assert launched is not None
    return (
        launched[launched.index("--max-budget-usd") + 1] if "--max-budget-usd" in launched else None
    )


def test_each_launch_is_capped_at_what_remains_of_a_limit_in_dollars(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    files = {**DOLLARS, "q=x/a=y/run.work.1.yaml": run("work", "earlier", dollars=0.25)}
    _ = tree(tmp_path, files)
    script(step({NOTES: COLON}), resume({NOTES: BLOCK}))
    code, _ = drive(capsys)
    assert code == 0
    assert (cap_of(1), cap_of(2)) == ("0.750000", "0.500000")  # 1 - 0.25, then less the run's 0.25


def test_no_cap_is_passed_under_a_limit_in_tokens(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    script(step({NOTES: COLON}), resume({NOTES: BLOCK}))
    _ = drive(capsys)
    assert (cap_of(1), cap_of(2)) == (None, None)


def test_a_resume_is_not_launched_when_the_run_has_spent_the_remainder(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path, {**DOLLARS, "spend-limit.yaml": [{**LIMIT, "dollars": 0.25}]})
    script(step({NOTES: COLON}), resume({NOTES: BLOCK}))
    code, lines = drive(capsys)
    assert (code, argv(2)) == (1, None)
    assert lines[1]["stop"] == "lint"


def test_a_run_past_twice_its_budget_is_killed_and_nothing_of_it_is_carried(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path, {**DOLLARS, "q=x/question.yaml": SHORT})
    script(step({NOTES: "- |\n  done\n"}, sleep=6))
    started = time.monotonic()
    code, lines = drive(capsys)
    assert time.monotonic() - started < 4
    assert (code, lines[0]["ran"], lines[0]["stopped-by"]) == (0, "work", "time")
    assert not (tmp_path / NOTES).exists()
    record = last_run(capsys)
    assert (record["stopped-by"], minutes(record)) == ("time", True)
    assert record["dropped"] == [{"path": NOTES, "reason": "run-failed"}]
    assert committed(tmp_path)[0] == "questions: work q=x/a=y"
    assert argv(2) is None, "a killed run is not resumed"


def test_a_resume_that_outlives_the_bound_is_killed_and_the_record_says_so(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path, {**DOLLARS, "q=x/question.yaml": SHORT})
    script(step({NOTES: COLON}), resume({NOTES: BLOCK}, sleep=6))
    started = time.monotonic()
    _, lines = drive(capsys)
    assert time.monotonic() - started < 4
    assert (lines[0]["stopped-by"], lines[0]["run-failed"] is not None) == ("time", True)
    assert not (tmp_path / NOTES).exists()
    record = last_run(capsys)
    assert (record["resumed"], minutes(record)) == (True, True)


def test_a_run_the_cap_stopped_says_so_and_carries_nothing(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path, DOLLARS)
    script(step({NOTES: "- |\n  done\n"}, events=[*LAUNCHED, CAPPED]))
    code, lines = drive(capsys)
    assert (code, lines[0]["stopped-by"]) == (0, "cost")
    assert not (tmp_path / NOTES).exists()
    _, spend = cli_lines(capsys, "spend")
    assert (last_run(capsys)["stopped-by"], spend[0]["dollars"]) == ("cost", 0.4)


def test_a_run_that_crashed_without_a_result_is_billed_from_its_transcripts(
    tmp_path: Path, put: Put, priced: None, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path, DOLLARS)
    script(step({NOTES: "- |\n  half\n"}, events=[], status=137, transcript=TRANSCRIPT))
    code, lines = drive(capsys)
    assert (code, lines[0]["ran"], lines[0]["dollars"]) == (0, "work", 0.2)
    record = last_run(capsys)
    assert record["billed"] == {
        "input-tokens": 6,
        "output-tokens": 12,
        "cache-read-input-tokens": 10,
        "cache-creation-input-tokens": 8,
        "dollars": 0.2,
    }
    assert record["tokens"] == 36
    assert not (tmp_path / NOTES).exists()


def test_a_run_that_crashed_with_nothing_priced_is_charged_its_cap(
    tmp_path: Path, put: Put, priced: None, capsys: pytest.CaptureFixture[str]
):
    unknown = ROWS + "1\t2\t3\t4\tunknown\n"
    _ = tree(tmp_path, {**DOLLARS, "spend-limit.yaml": [{**LIMIT, "dollars": 0.7}]})
    script(step(events=[], status=137, transcript=unknown))
    _, lines = drive(capsys)
    assert lines[0]["dollars"] == 0.7
    _, spend = cli_lines(capsys, "spend")
    assert (spend[0]["spent"], spend[0]["remaining"]) == (0.7, 0.0)


def test_a_killed_run_with_no_transcript_is_charged_its_cap(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path, {**DOLLARS, "q=x/question.yaml": SHORT})
    script(step(sleep=6))
    _, lines = drive(capsys)
    assert (lines[0]["stopped-by"], lines[0]["dollars"]) == ("time", 1.0)


def test_under_a_limit_in_tokens_a_run_with_no_bill_is_charged_all_that_was_left(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path, {**PROPOSED, "q=x/question.yaml": SHORT})
    script(step(sleep=6))
    _, lines = drive(capsys)
    assert (lines[0]["stopped-by"], lines[0]["dollars"], lines[0]["tokens"]) == (
        "time",
        0.0,
        1_000_000,
    )
    assert last_run(capsys)["billed"]["dollars"] == 0.0  # pyright: ignore[reportIndexIssue]
    assert last_run(capsys)["uncosted"] is True
    _, spend = cli_lines(capsys, "spend")
    assert (spend[0]["uncosted"], spend[0]["remaining"]) == (1, 0)


def test_a_resume_with_no_result_is_charged_what_remained_of_its_cap(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path, DOLLARS)
    script(step({NOTES: COLON}), step(events=[], status=1))
    _, lines = drive(capsys)
    assert argv(2) is not None, "the resume was launched"
    assert lines[0]["dollars"] == 1.0  # the run's 0.25, and the 0.75 the resume was capped at


def test_a_resume_with_no_result_is_billed_from_the_transcripts_both_runs_share(
    tmp_path: Path, put: Put, priced: None, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path, DOLLARS)
    script(
        step({NOTES: COLON}, transcript=TRANSCRIPT),
        step(events=[], status=1, transcript=TRANSCRIPT[len(ROWS) :]),
    )
    _, lines = drive(capsys)
    assert lines[0]["dollars"] == 0.4


def test_a_launch_that_never_started_is_a_stop_and_is_charged_nothing(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path, DOLLARS)
    script(step(events=[], status=2))
    code, lines = drive(capsys)
    assert (code, lines[0]["stop"], lines[0]["recorded"]) == (1, "launch", False)
    _, spend = cli_lines(capsys, "spend")
    assert (spend[0]["spent"], spend[0]["uncosted"]) == (0, 0)


def test_a_run_killed_with_no_output_is_recorded_uncosted_and_charged_its_cap(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path, DOLLARS)
    script(step(events=[], status=137))
    _ = drive(capsys)
    assert last_run(capsys)["uncosted"] is True
    _, spend = cli_lines(capsys, "spend")
    assert (spend[0]["uncosted"], spend[0]["dollars"]) == (1, 1.0)
    _, again = drive(capsys)
    assert again[0]["stop"] == "limit"


def test_a_costed_run_is_not_marked_uncosted(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path, DOLLARS)
    script(step())
    _ = drive(capsys)
    assert "uncosted" not in last_run(capsys)
    _, spend = cli_lines(capsys, "spend")
    assert spend[0]["uncosted"] == 0


def test_under_a_limit_in_tokens_a_resume_with_no_result_is_charged_what_remained(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path, PROPOSED)
    script(step({NOTES: COLON}), step(events=[], status=1))
    _ = drive(capsys)
    assert argv(2) is not None, "the resume was launched"
    assert last_run(capsys)["uncosted"] is True
    _, spend = cli_lines(capsys, "spend")
    assert (spend[0]["uncosted"], spend[0]["remaining"]) == (1, 0)
