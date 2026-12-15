"""T3, S2: a run that overruns its budget is waited for, however long it takes.

`drive` launches the run with no timeout (`subprocess.run` without one), so
the "twice its told budget" bound rests on the run's good behaviour alone.
Here the question's budget is 0.01 minutes (0.6 s) and the stand-in run takes
4 s.

Holds iff the turn ends within twice the budget, plus a second for git and
lint, or else prints a stop naming the overrun.
"""

import json
import time
from pathlib import Path

import pytest

from .ratchet_trees import ANSWER, QUESTION
from .test_drive import LAUNCHED, LIMIT, RESULT, Put, drive, tree
from .test_drive import put as put  # the fixture

BUDGET_MINUTES = 0.01


def test_attack_a_run_outlives_its_budget(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    files = {
        "spend-limit.yaml": [{**LIMIT, "tokens": 1_000_000}],
        "q=x/question.yaml": {**QUESTION, "budget-minutes": BUDGET_MINUTES},
        "q=x/a=y/answer.yaml": ANSWER,
    }
    _ = tree(tmp_path, files)
    events = json.dumps([*LAUNCHED, RESULT])
    put("claude", f"sleep 4\ncat <<'EOF'\n{events}\nEOF")
    started = time.monotonic()
    _, lines = drive(capsys)
    seconds = time.monotonic() - started
    assert lines[0]["ran"] == "work"
    overrun = [line for line in lines if "budget" in json.dumps(line.get("stop"))]
    assert seconds <= 2 * BUDGET_MINUTES * 60 + 1 or overrun, (seconds, lines)
