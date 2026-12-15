"""T2, S1: a propose run erases the broken answer beside it, and nothing derived shows it.

`propose` is offered on a question exactly when none of its answers is live,
that is, when every answer to it is broken or fails. The box makes the whole
`q=` directory writable, those answers included, and `drive` commits it with
`git add -- q=...`, which stages deletions. So a proposer that tidies away
the failed attempt removes a committed record, and with it the evidence
(FAILURES_KEPT) that this attempt was already paid for.

Holds iff, after the turn, a flagging report names the erased answer.
"""

from pathlib import Path

import pytest

from .attack_a import flagged, shown, status
from .ratchet_trees import ANSWER, BROKEN, QUESTION, judged
from .test_drive import LIMIT, Put, committed, drive, script, step, tree
from .test_drive import put as put  # the fixture

OLD = "q=x/a=old"


def test_attack_a_propose_erases_broken_answer(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    files = {
        "spend-limit.yaml": [{**LIMIT, "tokens": 1_000_000}],
        "q=x/question.yaml": QUESTION,
        **judged(OLD, verdict=BROKEN),
    }
    _ = tree(tmp_path, files)
    before = status(capsys)
    assert before[f"questions/{OLD}"] == "broken"
    script(step({f"questions/{OLD}": None, "questions/q=x/a=new/answer.yaml": ANSWER}))
    code, lines = drive(capsys)
    assert (code, lines[0]["ran"]) == (0, "propose")
    assert committed(tmp_path)[0] == "questions: propose q=x"
    assert not (tmp_path / "questions" / OLD).exists()
    assert shown(f"questions/{OLD}", flagged(capsys), before, status(capsys))
