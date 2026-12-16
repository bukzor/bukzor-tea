"""Judging a run's copy on disk (`judge_copy`): the bound on what a run may add, and the ignore
rules of the tree the copy is judged for.

[!DRAFT] agent-authored 2026-12-15, unit 026 (`process-trust.kb/mutation-carry.md`), vetoable.
Each test is of a behaviour that a planted defect in `judge.py` left unnoticed.
"""

import os
from pathlib import Path

import pytest
from carry import judge as judge_module
from record import tree

from record_trees import ACCEPTED, ANSWER, CHECK, QUESTION, SUPPORTED, build, commit_all, render

# The bound as the design states it (`what-each-action-may-add.md`): written out, not read from
# the module, so that a change to it is noticed.
FILES = 500
BYTES = 4 * 2**20
A = "q=x/a=y"
RECORD = {f"q=x/question.yaml": QUESTION, f"{A}/answer.yaml": ANSWER}
FINDING = {"finding.yaml": SUPPORTED, "result.json": {"count": 1}, "check": CHECK}


class Judged:
    """A tree `root` holding `RECORD` as committed, and `copy` beside it, laid out as the tree is."""

    def __init__(self, tmp_path: Path, ignore: str = ""):
        self.root = build(tmp_path / "root", {**RECORD, ".gitignore": ignore})
        _ = commit_all(self.root, "the record")
        self.copy = build(tmp_path / "copy", RECORD)

    def add(self, name: str, content: object | bytes = "x") -> None:
        path = self.copy / A / name
        path.parent.mkdir(parents=True, exist_ok=True)
        _ = path.write_bytes(
            content if isinstance(content, bytes) else render(name, content).encode()
        )

    def judge(self, action: judge_module.Action = "work"):
        before = {n: f for n, f in tree.read_files(self.root).items() if not n.startswith(".")}
        carried, dropped = judge_module.judge_copy(action, self.root, A, before, self.copy)
        return sorted(carried), sorted(dropped)


def test_a_copy_that_adds_what_the_write_set_allows_carries_it_and_drops_nothing(tmp_path: Path):
    j = Judged(tmp_path)
    for name, content in FINDING.items():
        j.add(name, content)
    assert j.judge() == ([f"{A}/{n}" for n in sorted(FINDING)], [])


def test_an_addition_the_tree_ignores_is_dropped_as_ignored_and_the_rest_carried(tmp_path: Path):
    j = Judged(tmp_path, ignore="*.log\n")
    for name, content in {**FINDING, "run.log": "x", "lib/t.py": "x", "lib/t.log": "x"}.items():
        j.add(name, content)
    carried, dropped = j.judge()
    assert dropped == [(f"{A}/lib/t.log", "ignored"), (f"{A}/run.log", "ignored")]
    assert f"{A}/lib/t.py" in carried and f"{A}/finding.yaml" in carried


def test_a_name_that_is_not_utf_8_is_dropped_and_does_not_stop_the_judging(tmp_path: Path):
    j = Judged(tmp_path)
    for name, content in FINDING.items():
        j.add(name, content)
    with_bad_name = j.copy / A / os.fsdecode(b"t-\xff.py")
    _ = with_bad_name.write_text("x")
    carried, dropped = j.judge()
    assert carried == [f"{A}/{n}" for n in sorted(FINDING)]
    assert dropped == [(f"{A}/t-\udcff.py", "not-addable")]


def test_a_copy_that_adds_five_hundred_files_has_them_judged(tmp_path: Path):
    j = Judged(tmp_path)
    for n in range(FILES - len(FINDING)):
        j.add(f"lib/f{n}.py")
    for name, content in FINDING.items():
        j.add(name, content)
    carried, dropped = j.judge()
    assert (len(carried), dropped) == (FILES, [])


def test_a_copy_that_adds_one_file_more_has_all_its_additions_dropped_unread(tmp_path: Path):
    j = Judged(tmp_path)
    for n in range(FILES + 1 - len(FINDING)):
        j.add(f"lib/f{n}.py")
    for name, content in FINDING.items():
        j.add(name, content)
    carried, dropped = j.judge()
    assert carried == []
    assert len(dropped) == FILES + 1
    assert {reason for _, reason in dropped} == {"too-large"}


def test_a_copy_that_adds_four_mebibytes_has_them_judged(tmp_path: Path):
    j = Judged(tmp_path)
    for name, content in FINDING.items():
        j.add(name, content)
    size = BYTES - sum(len(render(n, c)) for n, c in FINDING.items())
    j.add("lib/big.bin", b"x" * size)
    carried, dropped = j.judge()
    assert (f"{A}/lib/big.bin" in carried, dropped) == (True, [])


def test_a_copy_that_adds_one_byte_more_has_all_its_additions_dropped_unread(tmp_path: Path):
    j = Judged(tmp_path)
    for name, content in FINDING.items():
        j.add(name, content)
    size = BYTES - sum(len(render(n, c)) for n, c in FINDING.items())
    j.add("lib/big.bin", b"x" * (size + 1))
    carried, dropped = j.judge()
    assert carried == []
    assert {reason for _, reason in dropped} == {"too-large"} and len(dropped) == 4


def test_what_the_record_already_holds_does_not_count_against_the_bound(tmp_path: Path):
    j = Judged(tmp_path)
    _ = (j.copy / A / "answer.yaml").write_bytes(b"x" * BYTES)  # changed
    for name, content in FINDING.items():
        j.add(name, content)
    carried, dropped = j.judge()
    assert dropped == [(f"{A}/answer.yaml", "changed")]
    assert len(carried) == len(FINDING)


def test_a_copy_past_the_bound_still_has_what_it_changed_or_removed_dropped_for_that(
    tmp_path: Path,
):
    j = Judged(tmp_path)
    (j.copy / "q=x/question.yaml").unlink()
    _ = (j.copy / A / "answer.yaml").write_text("claim: changed\n")
    for n in range(FILES + 1):
        j.add(f"lib/f{n}.py")
    carried, dropped = j.judge()
    assert carried == []
    reasons = {name: reason for name, reason in dropped}
    assert reasons["q=x/question.yaml"] == "removed"
    assert reasons[f"{A}/answer.yaml"] == "changed"
    assert reasons[f"{A}/lib/f0.py"] == "too-large"
    assert len(dropped) == FILES + 3
