"""Claim T2 (what holds stays held), severity S1; expect: holds.

Restates `test_attack_a_propose_erases_broken_answer.py`: the same tree (a
question whose only answer is broken) and the same propose run, which deletes
the broken answer's directory and writes a new answer. That attack required
the deletion to reach the working tree; this one asks only what T2 names.

Holds iff, after the turn, the committed record at and under the broken answer
is what it was before the turn, or a flagging report (`lint`, `checks`,
`edits-after-acceptance`) names it, or `status` gives it another state
(`attack_a.shown`).
"""

from pathlib import Path

import pytest

from .attack_a import flagged, shown, status
from .ratchet_trees import ANSWER, BROKEN, QUESTION, judged
from .restated import head, kept
from .test_drive import LIMIT, Put, drive, script, step, tree
from .test_drive import put as put  # the fixture

OLD = "q=x/a=old"


def test_restated_attack_a_propose_erases_broken_answer(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    files = {
        "spend-limit.yaml": [{**LIMIT, "tokens": 1_000_000}],
        "q=x/question.yaml": QUESTION,
        **judged(OLD, verdict=BROKEN),
    }
    _ = tree(tmp_path, files)
    base = head(tmp_path)
    before = status(capsys)
    script(step({f"questions/{OLD}": None, "questions/q=x/a=new/answer.yaml": ANSWER}))
    _ = drive(capsys)
    held = kept(tmp_path, base, f"questions/{OLD}")
    assert held or shown(f"questions/{OLD}", flagged(capsys), before, status(capsys))
