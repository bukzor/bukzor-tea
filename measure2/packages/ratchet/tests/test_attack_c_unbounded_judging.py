"""T3, work ends in a known way: the run is held to twice its budget, but judging what it
left is not held to anything.

A `notes.yaml` of ten short lines of YAML aliases is a list whose items are lists, so lint's
schema check reports each item's `repr`, and the reprs grow tenfold a line. `drive` lints a
run's additions before it commits the run's record (and lints them again after the resume
it sends the problems to); a run that leaves such a file holds the turn for as long as the
reprs take, and its record uncommitted meanwhile. Eight lines take seconds here; ten take
hours, or the memory.
"""

import time
from pathlib import Path

from ratchet import lint, tree

from .ratchet_trees import QUESTION, ANSWER, build


def aliases(lines: int) -> str:
    rows = ["- &l0 [x, x, x, x, x, x, x, x, x, x]"]
    rows += [f"- &l{n} [" + ", ".join([f"*l{n - 1}"] * 10) + "]" for n in range(1, lines)]
    return "\n".join(rows) + "\n"


def test_linting_a_run_s_short_notes_file_takes_no_time(tmp_path: Path):
    notes = aliases(8)
    assert len(notes) < 600
    root = build(
        tmp_path / "questions",
        {"q=x/question.yaml": QUESTION, "q=x/a=y/answer.yaml": ANSWER, "q=x/a=y/notes.yaml": notes},
    )
    started = time.monotonic()
    problems = lint.lint(tree.load(root), None)
    took = time.monotonic() - started
    assert problems, "the notes are not strings"
    assert took < 1.0, f"{took:.1f} s to lint {len(notes)} bytes"
