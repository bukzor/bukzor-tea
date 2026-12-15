"""Attack on T3 (work ends in a known way), severity S2; expect: break.

`drive` launches a run with no time limit (`subprocess.run` without a
timeout), and the question's `budget-minutes` reaches the run only as a
number in its record. A run that takes far past twice its budget is waited
for, recorded and committed in a clean turn. The claim holds iff the run is
ended within twice its told budget (its record's `minutes` at most twice its
`budget-minutes`).
"""

import json
from pathlib import Path

import pytest

from .ratchet_trees import QUESTION
from .test_drive import LAUNCHED, PROPOSED, RESULT, Put, cli_lines, drive, put as put, tree

BUDGET = 0.02  # minutes: 1.2 s, so twice it is 2.4 s
SLOW = 5  # seconds the run takes


def test_attack_b_a_run_ends_within_twice_its_budget(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    files = {**PROPOSED, "q=x/question.yaml": {**QUESTION, "budget-minutes": BUDGET}}
    _ = tree(tmp_path, files)
    events = json.dumps([*LAUNCHED, RESULT])
    put("claude", f"sleep {SLOW}\ncat <<'EOF'\n{events}\nEOF")
    code, lines = drive(capsys)
    assert lines[0]["ran"] == "work", lines
    _, runs = cli_lines(capsys, "runs")
    minutes, budget = runs[-1]["minutes"], runs[-1]["budget-minutes"]
    assert isinstance(minutes, float) and isinstance(budget, float), runs
    assert minutes <= 2 * budget, ("a run past twice its budget was let run", code, runs[-1])
