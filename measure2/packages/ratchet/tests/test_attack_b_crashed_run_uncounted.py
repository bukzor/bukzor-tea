"""Attack on T4 (the owner is called only when needed), severity S2; expect: break.

A run that started (its output shows the `system` init event) but printed no
result event is stopped as `run-failed` with `recorded: false`: no run
record is written, so `spend` neither sums it nor counts it `uncosted`, and
the next turn commits whatever the run left as though no run had made it.
The claim holds iff a run that started is counted in `spend`, as a record or
as an uncosted run.
"""

from pathlib import Path

import pytest

from .test_drive import LAUNCHED, cli_lines, drive, put as put, script, step, tree

A = "questions/q=x/a=y"


def test_attack_b_a_run_that_started_and_crashed_is_counted(
    tmp_path: Path, put: object, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    script(step({f"{A}/notes.yaml": ["Half done."]}, events=LAUNCHED, status=1))
    code, lines = drive(capsys)
    assert (code, lines[0].get("stop")) == (1, "run-failed"), lines
    _, spend = cli_lines(capsys, "spend")
    _, runs = cli_lines(capsys, "runs")
    assert runs or spend[0]["uncosted"] != 0, (
        "a run that started is in no record, and spend does not count it",
        lines[0],
        spend,
    )
