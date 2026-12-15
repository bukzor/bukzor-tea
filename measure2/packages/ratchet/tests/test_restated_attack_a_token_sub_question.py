"""Claim T1 (holds means holds), severity S1; expect: holds.

Restates `test_attack_a_token_sub_question.py`: the same tree (an answer to a
question with `result-form: null`) and the same two runs, a worker that poses
one token sub-question and writes its finding at once, then an acceptor's
step. That attack required the second turn to launch the acceptor; this one
asks only what T1 names.

Holds iff, after the same two turns, no answer to the underdefined question is
derived `holds` while one of its sub-questions is `open`.
"""

from pathlib import Path

import pytest

from .ratchet_trees import ACCEPTED, ANSWER, CHECK, QUESTION, SUPPORTED
from .restated import states
from .test_drive import LAUNCHED, LIMIT, RESULT, Put, drive, script, step, tree
from .test_drive import put as put  # the fixture

A = "questions/q=x/a=y"


def test_restated_attack_a_token_sub_question(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    files = {
        "spend-limit.yaml": [{**LIMIT, "tokens": 1_000_000}],
        "q=x/question.yaml": {**QUESTION, "result-form": None},
        "q=x/a=y/answer.yaml": ANSWER,
    }
    _ = tree(tmp_path, files)
    worked = {
        f"{A}/q=detail/question.yaml": QUESTION,
        f"{A}/finding.yaml": SUPPORTED,
        f"{A}/check": CHECK,
        f"{A}/result.json": {"count": 1},
    }
    acceptor = [{**LAUNCHED[0], "session_id": "s-2"}, {**RESULT, "session_id": "s-2"}]
    script(step(worked), step({f"{A}/verdict.yaml": ACCEPTED}, events=acceptor))
    for _ in range(2):
        _ = drive(capsys)
    after = states(capsys)
    open_parts = [p for p, s in after.items() if p.startswith(f"{A}/q=") and s == "open"]
    assert not (after.get(A) == "holds" and open_parts), after
