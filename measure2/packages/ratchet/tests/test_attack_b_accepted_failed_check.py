"""Attack on T1 (holds means holds), severity S1; expect: break.

An acceptor reruns `check` and records its exit status in `check-exit`, then
judges. Nothing derived reads `check-exit`: a verdict `accepted` with
`check-exit: 1`, on an answer whose `check` does exit 1, lints clean, is
committed by a clean turn, and derives `holds`; another question may then
name it as a given (posed here by hand, after the turn). The claim holds iff an answer whose own acceptor saw its
check fail is not derived `holds` (or the turn stops on it).
"""

from pathlib import Path

import pytest

from .ratchet_trees import ACCEPTED, QUESTION, build, worked
from .test_drive import LIMIT, cli_lines, drive, put as put, script, step, tree

ANSWER = "questions/q=x/a=y"
FAILING = "#!/bin/sh\nexit 1\n"


def test_attack_b_an_answer_whose_check_failed_its_acceptor_does_not_hold(
    tmp_path: Path, put: object, capsys: pytest.CaptureFixture[str]
):
    records = {**worked("q=x/a=y"), "q=x/a=y/check": FAILING}
    leaning = {"question": "Next?", "result-form": "a number", "givens": [{"answer": ANSWER}]}
    files = {
        "spend-limit.yaml": [{**LIMIT, "tokens": 1_000_000}],
        "q=x/question.yaml": QUESTION,
        **records,
    }
    _ = tree(tmp_path, files)
    verdict = {**ACCEPTED, "check-exit": 1, "evidence": "The check failed; the reasoning holds."}
    script(step({f"{ANSWER}/verdict.yaml": verdict}))
    code, lines = drive(capsys)
    assert lines[0]["ran"] == "accept", lines
    _ = build(tmp_path / "questions", {"q=z/question.yaml": leaning})
    _, status = cli_lines(capsys, "status")
    state = {line["path"]: line["state"] for line in status}[ANSWER]
    lint_code, problems = cli_lines(capsys, "lint")
    assert code != 0 or state != "holds" or lint_code != 0, (
        "accepted with its check failing, and a given resting on it lints clean",
        lines,
        problems,
    )
