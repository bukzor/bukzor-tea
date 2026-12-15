"""T1, S1: an underdefined question gets a holding answer through a sub-question nobody answers.

An answer to a question with `result-form: null` "may reach a finding only by
first posing sharper sub-questions". `lint` checks only that the answer has a
`q=` child when it has a finding; `derive` ignores the child's state once a
finding exists; and `next` offers `accept` before `propose`, and nothing
beneath an answer that holds. So a worker that poses one token sub-question
and writes its finding in the same run gets the finding accepted, the
question answered, and the sub-question never even proposed on.

Holds iff no answer to an underdefined question holds while one of its
sub-questions is open.
"""

from pathlib import Path

import pytest

from .attack_a import status
from .ratchet_trees import ACCEPTED, ANSWER, CHECK, QUESTION, SUPPORTED
from .test_drive import LAUNCHED, LIMIT, RESULT, Put, drive, script, step, tree
from .test_drive import put as put  # the fixture

A = "questions/q=x/a=y"


def test_attack_a_token_sub_question(tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]):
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
    ran = [drive(capsys)[1][0].get("ran") for _ in range(2)]
    assert ran == ["work", "accept"]
    after = status(capsys)
    held = [p for p, s in after.items() if s == "holds" and p == A]
    open_parts = [p for p, s in after.items() if p.startswith(f"{A}/q=") and s == "open"]
    assert not (held and open_parts), after
