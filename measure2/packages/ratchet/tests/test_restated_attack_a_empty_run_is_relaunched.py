"""Claim T3 (work ends in a known way), with T4, severity S2; expect: holds.

Restates `test_attack_a_empty_run_is_relaunched.py`: the same trees (a
question with no answer, for propose; a proposed answer, for work) and the
same three turns, each a run that leaves nothing. That attack required the
second turn not to launch the same role on the same directory; this one asks
only what T3 and T4 name.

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

from .ratchet_trees import QUESTION
from .restated import codes, launches, lines
from .test_drive import LIMIT, PROPOSED, Put, drive, script, step, tree
from .test_drive import put as put  # the fixture

TREES = {
    "propose": {
        "spend-limit.yaml": [{**LIMIT, "tokens": 1_000_000}],
        "q=x/question.yaml": QUESTION,
    },
    "work": PROPOSED,
}


@pytest.mark.parametrize("role", sorted(TREES))
def test_restated_attack_a_empty_run_is_relaunched(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str], role: str
):
    _ = tree(tmp_path, TREES[role])
    script(step(), step(), step())
    turns = [drive(capsys) for _ in range(3)]
    _, runs = lines(capsys, "runs")
    assert 1 <= launches() == len(runs), runs
    assert any(code != 0 for code in codes(turns)), turns
