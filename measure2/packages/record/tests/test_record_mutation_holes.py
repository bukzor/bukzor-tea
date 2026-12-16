"""Behaviours the mutation pass of unit 2026-12-16 (`measure2/units/2026-12-16-mutation-record`) found
no test for: a run whose `billed` has no `dollars` is uncosted, and an unparseable `question.yaml`
is reported as unparseable and not also as missing. Each test fails on a planted defect in
`derive.py` or `lint.py` that the earlier tests did not notice.
"""

from pathlib import Path

import pytest

from record import derive, isolated_git, lint, tree
from record_trees import ANSWER, QUESTION, build, run

BILLED_TOKENS = {
    "input-tokens": 1,
    "output-tokens": 2,
    "cache-read-input-tokens": 0,
    "cache-creation-input-tokens": 0,
}
A = "q=x/a=y"


def load(tmp_path: Path, files: dict[str, object]) -> tree.Node:
    return tree.load(build(tmp_path / "questions", files))


class TestUncostedIsTheRunsWithNoDollars:
    def test_a_billed_run_with_no_dollars_is_uncosted_and_spends_no_dollars(self, tmp_path: Path):
        """`uncosted` counts the records with no `billed.dollars`, which count as zero dollars.
        This record fails its schema (`billed` requires `dollars`); spend is total over any tree."""
        files: dict[str, object] = {
            "q=x/question.yaml": QUESTION,
            f"{A}/answer.yaml": ANSWER,
            f"{A}/run.work.1.yaml": {**run("work", "w"), "billed": BILLED_TOKENS},
        }
        spend = derive.spend(load(tmp_path, files))
        assert spend["uncosted"] == 1
        assert spend["dollars"] == 0

    def test_a_billed_run_with_dollars_is_costed(self, tmp_path: Path):
        """The control: with `billed.dollars` present, the same run is costed and not uncosted."""
        files: dict[str, object] = {
            "q=x/question.yaml": QUESTION,
            f"{A}/answer.yaml": ANSWER,
            f"{A}/run.work.1.yaml": {
                **run("work", "w"),
                "billed": {**BILLED_TOKENS, "dollars": 0.25},
            },
        }
        spend = derive.spend(load(tmp_path, files))
        assert spend["uncosted"] == 0
        assert spend["dollars"] == 0.25


class TestAnUnparseableRecordIsReportedOnlyAsUnparseable:
    def test_an_unparseable_question_is_reported_once_as_not_parsing(self, tmp_path: Path):
        """`question.yaml` is there, so the directory has its record: the one problem is that it
        does not parse, not also that it is missing."""
        root = build(tmp_path / "questions", {"q=x/question.yaml": "question: [unclosed\n"})
        problems = lint.lint(tree.load(root), None)
        found = [(p["rule"], p["path"].name, p["error"]) for p in problems]
        assert len(found) == 1
        rule, name, error = found[0]
        assert (rule, name) == ("record", "question.yaml")
        assert error.startswith("does not parse")

    def test_a_question_directory_with_no_question_yaml_is_reported_as_having_none(
        self, tmp_path: Path
    ):
        """The control: with no `question.yaml` at all, the directory is reported as having none."""
        root = build(tmp_path / "questions", {"q=x/notes.yaml": "a note\n"})
        problems = lint.lint(tree.load(root), None)
        assert ("record", "q=x", "has no question.yaml") in [
            (p["rule"], p["path"].name, p["error"]) for p in problems
        ]


class TestWhatIsKeptInTrashIsOnlyInvocationNames:
    def test_only_a_directory_named_exactly_for_an_invocation_is_kept(self, tmp_path: Path):
        """`cases` keeps an invocation's directory named for the time, and nothing that merely
        contains such a name."""
        names = [
            "2026-12-16T120000",
            "x2026-12-16T120000",
            "2026-12-16T120000-extra",
            "2026-12-16T120000.bak",
        ]
        for name in names:
            (tmp_path / name).mkdir()
        assert isolated_git.kept_in_trash(tmp_path) == frozenset({"2026-12-16T120000"})


class TestAddedWithNoStoreIsNothing:
    def test_a_store_that_vanishes_after_the_snapshot_adds_nothing_and_does_not_raise(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ):
        """`added` asked for entries since a snapshot, but the store is gone now: nothing added."""
        monkeypatch.setattr(isolated_git, "STORE", tmp_path / "no-such-store")
        assert isolated_git.added(frozenset({"before"})) == []
