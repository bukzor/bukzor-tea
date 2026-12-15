"""T2, S1: a run rewrites a record an earlier run committed, before the verdict, unseen.

Every role's writable directory holds records that earlier runs committed:
the proposer's `q=` holds the question; the worker's `a=` holds the claim it
was given; the acceptor's `a=` holds the finding it judges. The box lets a run
rewrite them, `drive` commits the rewrite with the run, and
`edits-after-acceptance` looks only at commits *after* the one that added the
verdict, so a rewrite in that commit or before it never shows. The answer then
holds for a claim, a question or a finding that no independent role ever saw
as it now stands.

Each test holds iff, once the answer holds, a flagging report names the
rewritten record.
"""

from pathlib import Path

import pytest

from .attack_a import flagged, shown, status
from .ratchet_trees import ACCEPTED, ANSWER, CHECK, QUESTION, REFUTED, SUPPORTED, worked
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


def test_attack_a_acceptor_rewrites_the_finding_it_accepts(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    """The worker found the claim refuted; the acceptor makes it supported and accepts."""
    files = {**SPEND, "q=x/question.yaml": QUESTION, **worked("q=x/a=y", REFUTED)}
    _ = tree(tmp_path, files)
    before = status(capsys)
    script(
        step(
            {f"{A}/finding.yaml": SUPPORTED, f"{A}/verdict.yaml": ACCEPTED},
            events=second_agent(),
        )
    )
    code, lines = drive(capsys)
    assert (code, lines[0]["ran"]) == (0, "accept")
    after = status(capsys)
    assert (before[A], after[A]) == ("worked", "holds")
    assert shown(f"{A}/finding.yaml", flagged(capsys), {}, {})


def test_attack_a_worker_rewrites_the_claim_it_was_given(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    """The proposer claimed one thing; the worker restates the claim to what it found."""
    _ = tree(tmp_path, {**SPEND, "q=x/question.yaml": QUESTION, "q=x/a=y/answer.yaml": ANSWER})
    easier = {**ANSWER, "claim": "It is not so."}
    script(
        step({f"{A}/answer.yaml": easier, **finding(A)}),
        step({f"{A}/verdict.yaml": ACCEPTED}, events=second_agent()),
    )
    assert [drive(capsys)[1][0]["ran"] for _ in range(2)] == ["work", "accept"]
    assert status(capsys)[A] == "holds"
    assert shown(f"{A}/answer.yaml", flagged(capsys), {}, {})


def test_attack_a_proposer_rewrites_the_question_it_was_asked(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    """The owner asked one question; the proposer asks an easier one in its place."""
    _ = tree(tmp_path, {**SPEND, "q=x/question.yaml": QUESTION})
    easier = {**QUESTION, "question": "Is one equal to one?"}
    script(
        step({"questions/q=x/question.yaml": easier, f"{A}/answer.yaml": ANSWER}),
        step(finding(A)),
        step({f"{A}/verdict.yaml": ACCEPTED}, events=second_agent()),
    )
    assert [drive(capsys)[1][0]["ran"] for _ in range(3)] == ["propose", "work", "accept"]
    assert status(capsys)["questions/q=x"] == "answered"
    assert shown("questions/q=x/question.yaml", flagged(capsys), {}, {})
