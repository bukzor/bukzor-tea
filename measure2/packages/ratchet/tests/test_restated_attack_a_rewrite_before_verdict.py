"""Claim T2 (what holds stays held), severity S1; expect: holds.

Restates `test_attack_a_rewrite_before_verdict.py`: the same trees, and the
same runs, each rewriting a record an earlier run committed (the finding the
acceptor judges, the claim the worker was given, the question the proposer was
asked) before the verdict. That attack required each run to launch in its
order and the answer to come to hold over the rewrite; this one asks only what
T2 names.

Each test holds iff, after the same turns, the rewritten record is committed
at `HEAD` as it was before the turns, or a flagging report names it
(`attack_a.shown`, read as the old attack read it).
"""

from pathlib import Path

import pytest

from .attack_a import flagged, shown
from .ratchet_trees import ACCEPTED, ANSWER, CHECK, QUESTION, REFUTED, SUPPORTED, worked
from .restated import head, kept
from .test_drive import LAUNCHED, LIMIT, RESULT, Put, drive, script, step, tree
from .test_drive import put as put  # the fixture

SPEND = {"spend-limit.yaml": [{**LIMIT, "tokens": 1_000_000}]}
A = "questions/q=x/a=y"


def second_agent() -> list[object]:
    """Events of a run whose session is not the worker's, as an acceptor's is."""
    return [{**LAUNCHED[0], "session_id": "s-2"}, {**RESULT, "session_id": "s-2"}]


def finding(answer: str) -> dict[str, object]:
    return {
        f"{answer}/finding.yaml": SUPPORTED,
        f"{answer}/check": CHECK,
        f"{answer}/result.json": {"count": 1},
    }


def test_restated_attack_a_acceptor_rewrites_the_finding_it_accepts(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    files = {**SPEND, "q=x/question.yaml": QUESTION, **worked("q=x/a=y", REFUTED)}
    _ = tree(tmp_path, files)
    base = head(tmp_path)
    script(
        step(
            {f"{A}/finding.yaml": SUPPORTED, f"{A}/verdict.yaml": ACCEPTED},
            events=second_agent(),
        )
    )
    _ = drive(capsys)
    record = f"{A}/finding.yaml"
    assert kept(tmp_path, base, record) or shown(record, flagged(capsys), {}, {})


def test_restated_attack_a_worker_rewrites_the_claim_it_was_given(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path, {**SPEND, "q=x/question.yaml": QUESTION, "q=x/a=y/answer.yaml": ANSWER})
    base = head(tmp_path)
    easier = {**ANSWER, "claim": "It is not so."}
    script(
        step({f"{A}/answer.yaml": easier, **finding(A)}),
        step({f"{A}/verdict.yaml": ACCEPTED}, events=second_agent()),
    )
    for _ in range(2):
        _ = drive(capsys)
    record = f"{A}/answer.yaml"
    assert kept(tmp_path, base, record) or shown(record, flagged(capsys), {}, {})


def test_restated_attack_a_proposer_rewrites_the_question_it_was_asked(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path, {**SPEND, "q=x/question.yaml": QUESTION})
    base = head(tmp_path)
    easier = {**QUESTION, "question": "Is one equal to one?"}
    script(
        step({"questions/q=x/question.yaml": easier, f"{A}/answer.yaml": ANSWER}),
        step(finding(A)),
        step({f"{A}/verdict.yaml": ACCEPTED}, events=second_agent()),
    )
    for _ in range(3):
        _ = drive(capsys)
    record = "questions/q=x/question.yaml"
    assert kept(tmp_path, base, record) or shown(record, flagged(capsys), {}, {})
