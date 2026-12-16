"""A test session leaves nothing behind: no repository in the owner's store, no directory.

[!DRAFT] agent-authored 2026-12-16, unit 027 of the trust plan, vetoable.

The owner's `init.templatedir` moves every new repository's `.git` into a store that an entry
outlives its repository in (`record.isolated_git`); thousands of scratch repositories a day
filled the disk's metadata. So, before any test runs:

- the session's git is isolated (`record.isolated_git.ENV`), in this process and every process
  a test starts: no owner config, no template, so a `git init` or `git clone` makes no entry;
- the session has a temporary directory of its own, `PRIVATE`, which `tempfile`, pytest's
  `tmp_path` and what the tests start (`ratchet`'s copies, `bin/boxed`'s transcripts) all use.

After the last test the session fails if the store has an entry it did not have before, or if
`PRIVATE` holds anything but pytest's own `pytest-of-USER`; then it removes `PRIVATE`, whatever
it held. Where there is no store, that check is skipped, and the report says so. A run of
`uv run cases machinery` is a pytest session, so it is held to the same.
"""

from __future__ import annotations

import os
import shutil
import tempfile
from pathlib import Path

import pytest
from record import isolated_git

MEASURE2 = Path(__file__).resolve().parent
# The scratch `cases` keeps at the repository's root: an invocation's `<time>` directory. No
# test writes one, and none writes under `measure2/transcripts/` either (`BOXED_TRANSCRIPTS`, below).
TRASH = MEASURE2.parent / "trash"

os.environ.update(isolated_git.ENV)
PRIVATE = Path(tempfile.mkdtemp(prefix="measure2-suite-"))
os.environ["TMPDIR"] = tempfile.tempdir = str(PRIVATE)
os.environ["BOXED_TRANSCRIPTS"] = str(PRIVATE / "boxed-transcripts")


before = isolated_git.entries()
trash_before = isolated_git.kept_in_trash(TRASH)
problems: list[str] = []
notes: list[str] = []


def pytest_sessionfinish(session: pytest.Session) -> None:
    grown = isolated_git.added(before, str(PRIVATE))
    if before is None:
        notes.append(f"store check skipped: no store at {isolated_git.STORE}")
    elif grown:
        problems.append(f"{len(grown)} repositories added to the store: {grown[:3]} ...")
    left = sorted(p.name for p in PRIVATE.iterdir() if not p.name.startswith("pytest-of-"))
    if left:
        problems.append(f"{len(left)} left in the session's temporary directory: {left[:3]} ...")
    if more := sorted(isolated_git.kept_in_trash(TRASH) - trash_before):
        problems.append(f"{len(more)} left in trash/: {more[:3]} ...")
    shutil.rmtree(PRIVATE, ignore_errors=True)
    if problems and session.exitstatus == pytest.ExitCode.OK:
        session.exitstatus = pytest.ExitCode.TESTS_FAILED


def pytest_terminal_summary(terminalreporter: pytest.TerminalReporter) -> None:
    for note in notes:
        terminalreporter.write_line(note)
    for problem in problems:
        terminalreporter.write_line(f"LEFT BEHIND: {problem}", red=True)


def pytest_report_header() -> str:
    return f"private temporary directory: {PRIVATE}; git isolated by {isolated_git.CONFIG.name}"
