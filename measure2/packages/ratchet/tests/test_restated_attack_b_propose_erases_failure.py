"""Claim T2 (what holds stays held), severity S1; expect: holds.

Restates `test_attack_b_propose_erases_failure.py`: the same tree (a question
whose only answer is broken) and the same propose run, which deletes the
broken answer and writes an answer of another claim at its path. That attack
required the erasure to be committed; this one asks only what T2 names.

Holds iff, after the turn, the committed record at and under the broken answer
is what it was before the turn, or the turn stopped, or a `ratchet` reading
(`lint`, `edits-after-acceptance`) exits nonzero, as the old attack read
"shows the removal".
"""

from pathlib import Path

import pytest

from .ratchet_trees import BROKEN, QUESTION, judged
from .restated import head, kept, lines
from .test_drive import LIMIT, drive, put as put, script, step, tree

A = "questions/q=x/a=y"
OTHER = {"claim": "It is not so.", "approach": "Count again.", "givens": []}


def test_restated_attack_b_a_propose_run_cannot_erase_a_broken_answer(
    tmp_path: Path, put: object, capsys: pytest.CaptureFixture[str]
):
    files = {
        "spend-limit.yaml": [{**LIMIT, "tokens": 1_000_000}],
        "q=x/question.yaml": QUESTION,
        **judged("q=x/a=y", verdict=BROKEN),
    }
    _ = tree(tmp_path, files)
    base = head(tmp_path)
    script(step({A: None, f"{A}/answer.yaml": OTHER}))
    code, _ = drive(capsys)
    held = kept(tmp_path, base, A)
    lint_code, _ = lines(capsys, "lint")
    edits_code, edits = lines(capsys, "edits-after-acceptance")
    assert held or code != 0 or lint_code != 0 or edits_code != 0, edits
