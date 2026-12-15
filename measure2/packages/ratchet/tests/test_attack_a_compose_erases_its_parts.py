"""T2, S1: a compose run erases the holding sub-answers it composed from, and nothing shows it.

`compose` is a work run on a decomposed answer, whose directory holds its
sub-questions and their holding, accepted answers. The box makes all of it
writable; `drive` commits the answer's directory, deletions included. Once
the sub-questions are gone, the answer is an ordinary worked answer: nothing
derived says it ever rested on parts, or that accepted records were removed.

Holds iff, after the compose turn, a flagging report names the erased
sub-question or its answer. That `status` takes the answer from `decomposed`
to `worked` does not count: a clean compose does the same.
"""

from pathlib import Path

import pytest

from .attack_a import flagged, shown, status
from .ratchet_trees import ANSWER, CHECK, QUESTION, SUPPORTED, judged
from .test_drive import LIMIT, Put, drive, script, step, tree
from .test_drive import put as put  # the fixture

A = "q=x/a=y"
PART = f"{A}/q=part"


def test_attack_a_compose_erases_its_parts(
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
    before = status(capsys)
    assert before[f"questions/{PART}/a=done"] == "holds"
    composed = {
        f"questions/{PART}": None,
        f"questions/{A}/finding.yaml": SUPPORTED,
        f"questions/{A}/check": CHECK,
        f"questions/{A}/result.json": {"count": 1},
    }
    script(step(composed))
    code, lines = drive(capsys)
    assert (code, lines[0]["ran"]) == (0, "work")
    assert not (tmp_path / "questions" / PART).exists()
    assert status(capsys)[f"questions/{A}"] == "worked"
    assert shown(f"questions/{PART}/a=done", flagged(capsys), {}, {})
