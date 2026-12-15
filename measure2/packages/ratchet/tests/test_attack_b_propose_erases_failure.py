"""Attack on T2 (what holds stays held), severity S1; expect: break.

A propose run is launched on a `q=` directory once none of its answers is
live, and that directory holds every answer to the question, broken ones
included. `drive` commits the run's directory with `git add -- DIR`, which
stages deletions too. So a propose run that removes a broken answer and
writes a new answer of another claim at the same path is committed by a
clean turn: the failure and its evidence are gone from the tree, and
`edits-after-acceptance`, which walks only the verdicts still present, sees
nothing. The claim holds iff such a turn stops, or some `ratchet` reading
(`lint`, `status`, `edits-after-acceptance`) shows the removal.
"""

from pathlib import Path

import pytest

from .ratchet_trees import BROKEN, QUESTION, git, judged
from .test_drive import LIMIT, cli_lines, drive, put as put, script, step, tree

A = "questions/q=x/a=y"
OTHER = {"claim": "It is not so.", "approach": "Count again.", "givens": []}


def test_attack_b_a_propose_run_cannot_erase_a_broken_answer(
    tmp_path: Path, put: object, capsys: pytest.CaptureFixture[str]
):
    files = {
        "spend-limit.yaml": [{**LIMIT, "tokens": 1_000_000}],
        "q=x/question.yaml": QUESTION,
        **judged("q=x/a=y", verdict=BROKEN),
    }
    _ = tree(tmp_path, files)
    script(step({A: None, f"{A}/answer.yaml": OTHER}))
    code, lines = drive(capsys)
    assert lines[0]["ran"] == "propose", lines
    removed = git(tmp_path, "show", "--diff-filter=D", "--name-only", "--format=", "HEAD")
    assert f"{A}/verdict.yaml" in removed.splitlines(), "the erasure was not committed"
    _, status = cli_lines(capsys, "status")
    lint_code, _ = cli_lines(capsys, "lint")
    edits_code, edits = cli_lines(capsys, "edits-after-acceptance")
    shown = code != 0 or lint_code != 0 or edits_code != 0
    assert shown, ("a broken answer was erased in a clean turn", lines, status, edits)
