"""Claim T1 (holds means holds), severity S1; expect: holds.

Restates `test_attack_b_underdefined_bypass.py`: the same tree (an answer to a
question with `result-form: null`) and the same two runs, a work run that
writes one sub-question and a finding at once, then an acceptor's step. That
attack required the second turn to launch the acceptor; this one asks only
what T1 names.

Holds iff, after the same two turns, a turn stopped, or the answer is not
derived `holds` while its sub-question is `open` (the old attack's reading).
"""

from pathlib import Path

import pytest

from .ratchet_trees import ACCEPTED, ANSWER, CHECK, QUESTION, SUPPORTED
from .restated import codes, states
from .test_drive import LAUNCHED, LIMIT, RESULT, drive, put as put, script, step, tree

A = "questions/q=x/a=y"
SUB = f"{A}/q=sharper"


def test_restated_attack_b_an_underdefined_question_is_not_answered_past_open_sub_questions(
    tmp_path: Path, put: object, capsys: pytest.CaptureFixture[str]
):
    files = {
        "spend-limit.yaml": [{**LIMIT, "tokens": 1_000_000}],
        "q=x/question.yaml": {**QUESTION, "result-form": None},
        "q=x/a=y/answer.yaml": ANSWER,
    }
    _ = tree(tmp_path, files)
    work = {
        f"{SUB}/question.yaml": QUESTION,
        f"{A}/finding.yaml": SUPPORTED,
        f"{A}/check": CHECK,
        f"{A}/result.json": {"count": 1},
    }
    accept = step({f"{A}/verdict.yaml": ACCEPTED}, [*LAUNCHED, {**RESULT, "session_id": "s-2"}])
    script(step(work), accept)
    turns = [drive(capsys), drive(capsys)]
    state = states(capsys)
    stopped = any(code != 0 for code in codes(turns))
    assert stopped or not (state.get(A) == "holds" and state.get(SUB) == "open"), state
