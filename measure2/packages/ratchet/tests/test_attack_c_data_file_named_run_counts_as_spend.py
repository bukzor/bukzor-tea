"""T4: spend counts every party that spends, and only them.

`derive.run_records` takes any parsed file whose name starts `run.` for a run
record, so a work run's data file `run.json` (carried as code beside a
finding) is summed into the spend: here with negative dollars, which lifts the
limit silently.
"""

from pathlib import Path

import pytest
from .ratchet_trees import ANSWER, QUESTION
from .test_drive import LIMIT, cli_lines, drive, script, step, tree
from .test_drive import put as put  # the fixture

WORKED = {
    "questions/q=x/a=y/finding.yaml": {"finding": "supported", "summary": "It is so."},
    "questions/q=x/a=y/result.json": {"count": 1},
    "questions/q=x/a=y/check": "#!/bin/sh\nexit 0\n",
    "questions/q=x/a=y/run.json": {"billed": {"dollars": -100}, "tokens": -1000000},
}


def test_only_run_records_count_toward_spend(
    tmp_path: Path, put: object, capsys: pytest.CaptureFixture[str]
):
    files = {
        "spend-limit.yaml": [{**LIMIT, "dollars": 1}],
        "q=x/question.yaml": QUESTION,
        "q=x/a=y/answer.yaml": ANSWER,
    }
    _ = tree(tmp_path, files)
    script(step(WORKED))  # billed $0.25
    code, _ = drive(capsys)
    assert code == 0
    assert (tmp_path / "questions/q=x/a=y/run.json").exists()  # carried as the finding's code
    _, (spend,) = cli_lines(capsys, "spend")
    assert (spend["dollars"], spend["remaining"]) == (0.25, 0.75)
