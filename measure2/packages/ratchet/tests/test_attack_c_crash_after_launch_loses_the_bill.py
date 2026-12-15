"""T4: every party that spends is counted, and `drive` ends a turn only in a stop.

`drive` writes a run's record into the working tree, then judges and carries what the run
left, and commits the record last. Whatever raises in between ends the turn with a traceback
and the record never committed: the run spent, and the record does not count it. Each test
here is a run that leaves its copy so that something in between raises.
"""

from pathlib import Path

import pytest

from .test_drive import PROPOSED, Put, script, step, tree
from .test_drive import put as put  # noqa: F401  the fixture

from .attack_c_support import A, BILLED_TOKENS, FINDING, scripted_finding_run, spent_tokens
from .attack_c_support import turn_even_if_it_raises


def test_a_finding_whose_code_replaces_a_committed_note_with_a_directory(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    """`tree.write_files` makes `notes.yaml/` where the working tree holds `notes.yaml`."""
    _ = tree(tmp_path, {**PROPOSED, "q=x/a=y/notes.yaml": ["The proposer's note."]})
    script(step({**FINDING, f"{A}/notes.yaml": None, f"{A}/notes.yaml/table.py": "x = 1\n"}))
    raised = turn_even_if_it_raises(capsys)
    assert spent_tokens(capsys) >= BILLED_TOKENS, f"the run's record was not committed: {raised!r}"
    assert raised is None, raised


def test_a_run_that_leaves_a_file_it_cannot_read(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    """`tree.read_file` raises on a file of mode 000 in the copy."""
    _ = tree(tmp_path)
    scripted_finding_run(put, '(a / "table.py").write_text("x"); (a / "table.py").chmod(0)')
    raised = turn_even_if_it_raises(capsys)
    assert spent_tokens(capsys) >= BILLED_TOKENS, f"the run's record was not committed: {raised!r}"
    assert raised is None, raised


def test_a_run_that_leaves_a_file_name_that_is_not_utf_8(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    """`git.ignored` cannot encode the name to ask git whether it is ignored."""
    _ = tree(tmp_path)
    scripted_finding_run(put, 'open(os.fsencode(str(a)) + b"/table-\\xff.py", "w").write("x")')
    raised = turn_even_if_it_raises(capsys)
    assert spent_tokens(capsys) >= BILLED_TOKENS, f"the run's record was not committed: {raised!r}"
    assert raised is None, raised
