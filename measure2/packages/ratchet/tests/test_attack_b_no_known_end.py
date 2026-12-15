"""Attack on T3 (work ends in a known way), severity S2; expect: break.

A work run must end as a finding, as sharper questions, or as a
composition. `drive` checks only that what a run leaves lints clean; a run
that leaves nothing at all lints clean, so the turn is clean (exit 0), the
answer stays `proposed`, and the next turn launches the same work again, with
nothing anywhere saying so. Three turns here, each a work run that writes
nothing. The claim holds iff a run that ends in none of the known ways stops
the turn, or the derived state shows it.
"""

from pathlib import Path

import pytest

from .test_drive import cli_lines, drive, put as put, script, step, tree

A = "questions/q=x/a=y"


def test_attack_b_a_work_run_that_leaves_nothing_does_not_pass_as_a_clean_turn(
    tmp_path: Path, put: object, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    script(step(), step(), step())
    turns = [drive(capsys) for _ in range(3)]
    assert [lines[0].get("ran") for _, lines in turns] == ["work"] * 3, turns
    _, status = cli_lines(capsys, "status")
    state = {line["path"]: line["state"] for line in status}[A]
    _, runs = cli_lines(capsys, "runs")
    assert any(code != 0 for code, _ in turns) or state != "proposed", (
        "three work runs ended in no known way, each a clean turn",
        [run["path"] for run in runs],
    )
