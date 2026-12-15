"""Attack on T1 (holds means holds), severity S1; expect: break.

A question with `result-form: null` cannot be settled by its givens; it is
answered only by sharper questions, and an answer resting on those is
composed from their results once each holds. Lint's `underdefined` rule asks
only that such an answer with a finding have some `q=` child. So a work run
writes one sub-question and, in the same run, a finding; the answer derives
`worked`, the accept action outranks the sub-question's propose, and an
accepted verdict makes it hold while its only sub-question is open. The
claim holds iff no answer to an underdefined question is derived `holds`
while a sub-question it rests on is unanswered.
"""

from pathlib import Path

import pytest

from .ratchet_trees import ACCEPTED, ANSWER, CHECK, QUESTION, SUPPORTED
from .test_drive import LAUNCHED, LIMIT, RESULT, cli_lines, drive, put as put, script, step, tree

A = "questions/q=x/a=y"
SUB = f"{A}/q=sharper"


def test_attack_b_an_underdefined_question_is_not_answered_past_open_sub_questions(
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
    assert [lines[0].get("ran") for _, lines in turns] == ["work", "accept"], turns
    _, status = cli_lines(capsys, "status")
    state = {line["path"]: line["state"] for line in status}
    stopped = any(code != 0 for code, _ in turns)
    assert stopped or not (state[A] == "holds" and state[SUB] == "open"), (
        "an underdefined question's answer holds over an open sub-question",
        state,
    )
