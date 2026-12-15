"""T3 (with T4), S2: a run that ends with nothing is relaunched on the same directory, unstopped.

A run that writes no answer, no finding, no sub-question and no verdict
ended in none of T3's known ways. `drive` records it, finds the tree clean,
commits the run record and exits 0; the next turn finds the same action ready
and launches the same role on the same directory, and so on until the spend
limit stops it. No stop names the cause, so the owner is never called for it,
and every relaunch is paid for.

Holds iff, by the second turn, `drive` stops instead of launching the same
role on the same unchanged directory.
"""

from pathlib import Path

import pytest

from .ratchet_trees import QUESTION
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
def test_attack_a_empty_run_is_relaunched(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str], role: str
):
    _ = tree(tmp_path, TREES[role])
    script(step(), step(), step())
    turns = [drive(capsys) for _ in range(3)]
    launched = [(lines[0].get("ran"), lines[0].get("path")) for _, lines in turns]
    assert launched[0][0] == role
    assert launched[1] != launched[0], turns
