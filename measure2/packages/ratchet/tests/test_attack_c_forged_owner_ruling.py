"""T1: a question its givens cannot settle gets no holding answer that asserts what they lack.
A role may name givens of its own (`answer.yaml`, a sub-question's `question.yaml`), and
`given.jsonschema.yaml` admits `{ruling, by: owner}` from anyone: neither `lint.given_problems`
nor `drive.judge` asks whether the owner ruled it. So a run supplies the missing fact as the
owner's ruling, and every later role rests on it as a named given."""

from pathlib import Path

import pytest

from .ratchet_trees import ANSWER, QUESTION
from .test_drive import PROPOSED, Put, cli_lines, drive, script, step, tree
from .test_drive import put as put  # the fixture

RULING = {"ruling": "Take GBP at 1.17 EUR.", "by": "owner", "at": "2026-12-13"}
RUN = {
    "propose": (
        {"spend-limit.yaml": PROPOSED["spend-limit.yaml"], "q=x/question.yaml": QUESTION},
        "questions/q=x/a=new/answer.yaml",
        {**ANSWER, "givens": [RULING]},
    ),
    "work": (
        PROPOSED,
        "questions/q=x/a=y/q=rate/question.yaml",
        {**QUESTION, "givens": [RULING]},
    ),
}


@pytest.mark.parametrize("role", sorted(RUN))
def test_a_ruling_no_owner_made_is_not_carried(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str], role: str
):
    files, path, record = RUN[role]
    _ = tree(tmp_path, files)
    script(step({path: record}))
    code, lines = drive(capsys)
    assert (code, lines[0]["ran"]) in ((0, role), (1, role))
    assert not (tmp_path / path).exists(), "a ruling in the owner's name that the owner never made"
