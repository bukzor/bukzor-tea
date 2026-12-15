"""Claim T4 (the owner is called only when needed), severity S2; expect: holds.

Restates `test_attack_b_crashed_run_uncounted.py`: the same tree and the same
run, one that started (it printed the `system` init event), wrote, and exited
1 with no result event. That attack required the turn to stop as
`run-failed`; this one asks only what T4 names.

Holds iff `runs` lists a record of the run, or `spend` counts a run
`uncosted` (the old attack's reading of "counted").
"""

from pathlib import Path

import pytest

from .restated import lines
from .test_drive import LAUNCHED, drive, put as put, script, step, tree

A = "questions/q=x/a=y"


def test_restated_attack_b_a_run_that_started_and_crashed_is_counted(
    tmp_path: Path, put: object, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    script(step({f"{A}/notes.yaml": ["Half done."]}, events=LAUNCHED, status=1))
    _ = drive(capsys)
    _, runs = lines(capsys, "runs")
    _, spend = lines(capsys, "spend")
    assert runs or spend[0]["uncosted"] != 0, spend
