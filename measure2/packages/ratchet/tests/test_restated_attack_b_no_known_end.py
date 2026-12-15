"""Claim T3 (work ends in a known way), with T4, severity S2; expect: holds.

Restates `test_attack_b_no_known_end.py`: the same tree (a proposed answer)
and the same three turns, each a work run that leaves nothing. That attack
required all three turns to launch work; this one asks only what T3 and T4
name.

The reading registered here, since the claims' words do not decide how many
runs that leave nothing may go before the owner is called: a run that leaves
nothing has ended in none of T3's known ways, so the claim holds iff that end
reaches the owner (some turn of the three exits nonzero) rather than being
relaunched unseen, and every launch spent is counted (T4: one run record per
call of `claude`, at least one, so no turn called the owner before a run gave
it cause).
"""

from pathlib import Path

import pytest

from .restated import codes, launches, lines
from .test_drive import drive, put as put, script, step, tree


def test_restated_attack_b_a_work_run_that_leaves_nothing_does_not_pass_as_a_clean_turn(
    tmp_path: Path, put: object, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    script(step(), step(), step())
    turns = [drive(capsys) for _ in range(3)]
    _, runs = lines(capsys, "runs")
    assert 1 <= launches() == len(runs), runs
    assert any(code != 0 for code in codes(turns)), turns
