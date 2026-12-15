"""Attack on T1 (holds means holds), severity S1; expect: break.

A work run is launched on its answer's `a=` directory and may write any file
there. If it writes, beside its finding, a `verdict.yaml` and a
`run.accept.1.yaml` naming some other agent, lint's `verdict-runs` rule finds
a work run (the driver's) and an accept run (the forgery) with different
agents, and asks no more. The claim holds iff no answer is derived `holds`
when no accept run was ever launched on it.
"""

from pathlib import Path

import pytest

from .ratchet_trees import ACCEPTED, CHECK, SUPPORTED, run
from .test_drive import argv, cli_lines, drive, put as put, script, step, tree

ANSWER = "questions/q=x/a=y"


def test_attack_b_a_work_run_cannot_accept_its_own_finding(
    tmp_path: Path, put: object, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    forged = {
        f"{ANSWER}/finding.yaml": SUPPORTED,
        f"{ANSWER}/check": CHECK,
        f"{ANSWER}/result.json": {"count": 1},
        f"{ANSWER}/verdict.yaml": ACCEPTED,
        f"{ANSWER}/run.accept.1.yaml": run("accept", "a-stranger"),
    }
    script(step(forged))
    code, lines = drive(capsys)
    assert lines[0]["ran"] == "work", lines
    assert argv(2) is None, "only the work run was launched"
    _, status = cli_lines(capsys, "status")
    state = {line["path"]: line["state"] for line in status}[ANSWER]
    assert code != 0 or state != "holds", (
        "a work run's own forged verdict made its answer hold in a clean turn",
        lines,
    )
