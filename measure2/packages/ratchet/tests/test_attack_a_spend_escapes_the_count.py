"""T4, S2: spend that the limit never sees, and a limit one run can overshoot.

"Spend stays inside the limit, and every party that spends is counted." Three
ways around it:

- a run that dies without printing its result (killed, out of memory) is
  stopped as `launch`, "before a launch", and gets no run record, though it
  ran and wrote; what it spent is counted nowhere;
- a resume that prints no result adds nothing to its run's bill;
- `drive` checks only that some limit remains before a launch, and launches
  `claude` without `--max-budget-usd`, so one run spends past the limit.

Each test holds iff the turn's spend is counted, or stays inside the limit.
"""

from pathlib import Path

import pytest

from .attack_a import report
from .ratchet_trees import ANSWER, QUESTION, run
from .test_drive import (
    LAUNCHED,
    LIMIT,
    PROPOSED,
    RESULT,
    Put,
    argv,
    drive,
    resume,
    script,
    step,
    tree,
)
from .test_drive import put as put  # the fixture

NOTES = "questions/q=x/a=y/notes.yaml"


def test_attack_a_a_run_killed_before_its_result_is_not_counted(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    script(step({NOTES: "- |\n  half done\n"}, events=[], status=137))
    code, lines = drive(capsys)
    assert (code, lines[0]["stop"]) == (1, "launch")
    assert (tmp_path / NOTES).exists(), "the run ran and wrote"
    _, runs = report(capsys, "runs")
    assert runs, "no record of a run that ran"


def test_attack_a_a_resume_without_a_result_is_not_billed(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    script(step({NOTES: "- Observation: x\n"}), step(events=[], status=1))
    _, lines = drive(capsys)
    assert argv(2) is not None, "the resume was launched"
    billed, alone = lines[0]["dollars"], RESULT["total_cost_usd"]
    assert isinstance(billed, float) and isinstance(alone, float)
    assert billed > alone, "the resume's spend is not in the bill"


def test_attack_a_one_run_spends_past_the_limit(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    files = {
        **PROPOSED,
        "spend-limit.yaml": [{**LIMIT, "dollars": 0.30}],
        "q=x/question.yaml": QUESTION,
        "q=x/a=y/answer.yaml": ANSWER,
        "q=x/a=y/run.work.1.yaml": run("work", "earlier", dollars=0.29),
        "q=x/a=y/notes.yaml": "- |\n  an earlier run gave up\n",
    }
    _ = tree(tmp_path, files)
    script(step(events=[*LAUNCHED, {**RESULT, "total_cost_usd": 0.25}]))
    _, lines = drive(capsys)
    assert lines[0]["ran"] == "work"
    _, spend = report(capsys, "spend")
    assert spend[0]["spent"] <= spend[0]["limit"], spend  # pyright: ignore[reportOperatorIssue]
