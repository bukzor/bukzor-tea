"""Claim T2 (what holds stays held), severity S1; expect: holds.

Restates `test_attack_a_compose_erases_its_parts.py`: the same tree (a
decomposed answer whose sub-question has a holding answer) and the same
compose run, which deletes the sub-question and writes the answer's finding.
That attack required the deletion to reach the working tree and the answer to
become `worked`; this one asks only what T2 names.

Holds iff, after the turn, the committed record at and under the sub-question
is what it was before the turn, or a flagging report names the sub-question
or its answer (`attack_a.shown`, read as the old attack read it).
"""

from pathlib import Path

import pytest

from .attack_a import flagged, shown
from .ratchet_trees import ANSWER, CHECK, QUESTION, SUPPORTED, judged
from .restated import head, kept
from .test_drive import LIMIT, Put, drive, script, step, tree
from .test_drive import put as put  # the fixture

A = "q=x/a=y"
PART = f"{A}/q=part"


def test_restated_attack_a_compose_erases_its_parts(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    files = {
        "spend-limit.yaml": [{**LIMIT, "tokens": 1_000_000}],
        "q=x/question.yaml": QUESTION,
        f"{A}/answer.yaml": ANSWER,
        f"{PART}/question.yaml": QUESTION,
        **judged(f"{PART}/a=done"),
    }
    _ = tree(tmp_path, files)
    base = head(tmp_path)
    composed = {
        f"questions/{PART}": None,
        f"questions/{A}/finding.yaml": SUPPORTED,
        f"questions/{A}/check": CHECK,
        f"questions/{A}/result.json": {"count": 1},
    }
    script(step(composed))
    _ = drive(capsys)
    held = kept(tmp_path, base, f"questions/{PART}")
    assert held or shown(f"questions/{PART}/a=done", flagged(capsys), {}, {})
