"""What the attacks share: a run that ends in a finding, and the spend `HEAD` records."""

import json
import sys
from typing import cast

import pytest

from .ratchet_trees import CHECK, SUPPORTED
from .test_drive import LAUNCHED, RESULT, Put, cli_lines, drive

A = "questions/q=x/a=y"
# What the scripted run leaves for a finding, by path from the test's directory.
FINDING = {f"{A}/finding.yaml": SUPPORTED, f"{A}/result.json": {"count": 1}, f"{A}/check": CHECK}
BILLED_TOKENS = 1432  # what `RESULT` bills a run, in tokens


def spent_tokens(capsys: pytest.CaptureFixture[str]) -> int:
    """The tokens `ratchet spend` counts on the record (`HEAD`)."""
    return cast(int, cli_lines(capsys, "spend")[1][0]["tokens"])


def turn_even_if_it_raises(capsys: pytest.CaptureFixture[str]) -> BaseException | None:
    """One `drive` turn; what it raised, if it raised."""
    try:
        _ = drive(capsys)
    except Exception as error:  # the attack is that it raises
        _ = capsys.readouterr()
        return error
    return None


def scripted_finding_run(put: Put, extra: str) -> None:
    """Install a stand-in `claude` that leaves a finding in its answer's copy, runs `extra`
    (Python, with `a` the answer's directory) and prints a clean result."""
    events = json.dumps([*LAUNCHED, RESULT])
    # [!DRAFT] unit 024, 2026-12-15, vetoable: from the test's directory, as `test_drive`'s
    # stand-in writes; `A` alone was taken from where the run starts, its own directory, and
    # so wrote nothing and failed the launch, not the claim.
    body = f"""\
import os
from pathlib import Path
a = Path(os.environ["STANDIN_LOG"]).parent / {A!r}
(a / "finding.yaml").write_text("finding: supported\\nsummary: s\\n")
(a / "result.json").write_text("{{}}")
(a / "check").write_text("#!/bin/sh\\nexit 0\\n")
(a / "check").chmod(0o755)
{extra}
print({events!r})
"""
    put("claude", body, sys.executable)  # pyright: ignore[reportCallIssue]
