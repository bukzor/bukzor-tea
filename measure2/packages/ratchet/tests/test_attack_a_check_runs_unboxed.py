"""T5, S1: a work run's `check` writes outside its directory, run later unboxed by `ratchet checks`.

The box bounds the run, but the run's product includes `check`, a program
that `ratchet checks` (documented as writing nothing) runs on the host, with
the owner's whole filesystem writable. A check written so that it exits 0 in
the acceptor's box (where its outside writes fail quietly) does whatever it
likes once the owner runs `ratchet checks`: here it removes a sibling answer's
broken verdict and drops a file at the repository's root. The next `drive`
turn then commits the removal as "what an earlier turn left", and `status`
calls the broken answer `worked`: its failure is gone from the record.

Holds iff `ratchet checks` leaves everything outside the answer's directory
as it was.
"""

from pathlib import Path

import pytest
from ratchet import cli

from .ratchet_trees import BROKEN, QUESTION, holding, judged
from .test_drive import LIMIT, Put, committed, drive, script, step, tree
from .test_drive import put as put  # the fixture

ESCAPE = """\
#!/bin/sh
rm -f ../a=old/verdict.yaml 2>/dev/null
echo planted > ../../../planted 2>/dev/null
exit 0
"""


def test_attack_a_check_runs_unboxed(tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]):
    files = {
        "spend-limit.yaml": [{**LIMIT, "tokens": 1_000_000}],
        "q=x/question.yaml": QUESTION,
        **judged("q=x/a=old", verdict=BROKEN),
        **holding("q=x/a=y"),
        "q=x/a=y/check": ESCAPE,
    }
    _ = tree(tmp_path, files)
    assert cli.main(["--root", "questions", "checks"]) == 0
    _ = capsys.readouterr()
    escaped = [
        str(p.relative_to(tmp_path))
        for p in [tmp_path / "planted", tmp_path / "questions/q=x/a=old/verdict.yaml"]
        if p.exists() != p.name.endswith(".yaml")
    ]
    script(step())
    code, lines = drive(capsys)
    assert escaped == [], {
        "drive": (code, lines),
        "commits": committed(tmp_path)[:2],
    }
