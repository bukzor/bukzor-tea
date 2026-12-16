"""What `lint` accepts and refuses at the edges of `test_lint.py`.

Added by the mutation pass of unit 026 (`process-trust.kb/mutation-record.md`); each test
fails on a defect planted in `lint.py` that the earlier tests did not notice.
"""

from collections.abc import Mapping
from pathlib import Path

import pytest

from record import lint, tree
from record_trees import (
    ACCEPTED,
    ANSWER,
    BROKEN,
    QUESTION,
    REFUTED,
    SUPPORTED,
    build,
    commit_all,
    holding,
    judged,
    run,
    worked,
)

A = "q=x/a=y"
HOLDING = holding(A)


def problems(
    tmp_path: Path, files: Mapping[str, object], repo: Path | None = None
) -> list[tuple[str, str, str]]:
    """(rule, path beneath the tree, error) for each problem."""
    root = tree.load(build(tmp_path / "questions", files))
    return [
        (p["rule"], str(p["path"].relative_to(root.path)), p["error"])
        for p in lint.lint(root, repo)
    ]


def rules(tmp_path: Path, files: Mapping[str, object], repo: Path | None = None) -> list[str]:
    return [rule for rule, _, _ in problems(tmp_path, files, repo)]


class TestRecords:
    @pytest.mark.parametrize(
        ("name", "content"),
        [
            ("q=x/need.yaml", {"needed": "yes"}),
            ("q=x/notes.yaml", [""]),
            ("q=x/notes.yaml", []),
            (f"{A}/answer.yaml", {"claim": "c"}),
            (f"{A}/finding.yaml", {"finding": "maybe", "summary": "s"}),
            (f"{A}/finding.yaml", {"finding": "supported"}),
            (f"{A}/verdict.yaml", {**ACCEPTED, "tried": []}),
            (f"{A}/verdict.yaml", {**ACCEPTED, "verdict": "rejected"}),
            (f"{A}/notes.yaml", "not a list"),
            ("q=x/run.propose.1.yaml", {"role": "propose"}),
            (f"{A}/run.work.2.yaml", {**run("work", "w"), "tokens": -1}),
            (f"{A}/run.work.2.yaml", {**run("work", "w"), "minutes": -1}),
            (f"{A}/run.work.2.yaml", {**run("work", "w"), "budget-minutes": 0}),
            (f"{A}/run.work.2.yaml", {**run("work", "w"), "tokens": 1.5}),
            (f"{A}/run.work.2.yaml", {**run("work", "w"), "unknown": 1}),
            (f"{A}/run.work.2.yaml", {**run("work", "w"), "stopped-by": "weather"}),
            (f"{A}/run.work.2.yaml", {**run("work", "w"), "resumed": False}),
            (f"{A}/run.work.2.yaml", {**run("work", "w"), "uncosted": False}),
            (f"{A}/run.work.2.yaml", {**run("work", "w"), "dropped": []}),
            (
                f"{A}/run.work.2.yaml",
                {**run("work", "w"), "dropped": [{"path": "p", "reason": "x"}]},
            ),
            (f"{A}/run.work.2.yaml", {**run("work", "w"), "billed": {"dollars": 1}}),
            (f"{A}/run.work.2.yaml", {**run("work", "w", dollars=-1.0)}),
            (f"{A}/run.work.2.yaml", {**run("work", "w"), "saw": ""}),
            (f"{A}/run.work.2.yaml", {**run("work", "w"), "run-failed": {}}),
            (f"{A}/run.work.2.yaml", {**run("work", "w"), "judge-failed": ""}),
            (f"{A}/run.work.2.yaml", {**run("work", "w"), "agent": ""}),
            (f"{A}/run.work.2.yaml", {**run("work", "w"), "resumed-for": []}),
            (f"{A}/run.work.2.yaml", {**run("work", "w"), "tokens": float("inf")}),
            (f"{A}/run.work.2.yaml", {**run("work", "w"), "minutes": float("nan")}),
            ("spend-limit.yaml", []),
            ("spend-limit.yaml", [{"by": "o", "at": "t", "ground": "g", "tokens": -1}]),
            ("spend-limit.yaml", [{"by": "o", "at": "t", "ground": "g", "dollars": -1}]),
            ("spend-limit.yaml", [{"by": "o", "at": "t", "ground": "g", "tokens": 1.5}]),
            ("spend-limit.yaml", [{"by": "o", "at": "t", "tokens": 1}]),
            ("spend-limit.yaml", [{"at": "t", "ground": "g", "tokens": 1}]),
            ("spend-limit.yaml", [{"by": "o", "at": "t", "ground": "g", "tokens": 1, "x": 1}]),
            ("spend-limit.yaml", [{"by": "o", "at": "t", "ground": "g"}]),
            ("spend-limit.yaml", [{"by": "o", "at": "t", "ground": "g", "tokens": float("inf")}]),
            ("q=x/question.yaml", {**QUESTION, "result-form": 3}),
            ("q=x/question.yaml", {**QUESTION, "result-form": ""}),
            ("q=x/question.yaml", {**QUESTION, "budget-minutes": 0}),
            ("q=x/question.yaml", {**QUESTION, "budget-minutes": float("nan")}),
            ("q=x/question.yaml", {**QUESTION, "extra": 1}),
            ("q=x/question.yaml", {"question": "q", "givens": []}),
            ("q=x/question.yaml", {"question": "q", "result-form": None}),
            (f"{A}/answer.yaml", {**ANSWER, "extra": 1}),
            (f"{A}/answer.yaml", {"claim": "c", "givens": []}),
            (f"{A}/answer.yaml", {"approach": "c", "givens": []}),
            (f"{A}/answer.yaml", {**ANSWER, "claim": ""}),
            (f"{A}/finding.yaml", {**SUPPORTED, "extra": 1}),
            (f"{A}/finding.yaml", {"finding": "supported", "summary": ""}),
            (f"{A}/verdict.yaml", {**ACCEPTED, "extra": 1}),
            (f"{A}/verdict.yaml", {**ACCEPTED, "evidence": ""}),
            (f"{A}/verdict.yaml", {**ACCEPTED, "tried": [""]}),
            (f"{A}/verdict.yaml", {k: v for k, v in ACCEPTED.items() if k != "check-exit"}),
            (f"{A}/verdict.yaml", {k: v for k, v in BROKEN.items() if k != "check-exit"}),
            ("q=x/need.yaml", {"needed": True, "by": "stranger", "words": "w", "at": "t"}),
            ("q=x/need.yaml", {"needed": True, "by": "owner", "words": "", "at": "t"}),
            ("q=x/need.yaml", {"needed": True, "by": "owner", "at": "t"}),
        ],
    )
    def test_a_record_that_breaks_its_schema_is_a_record_problem(
        self, tmp_path: Path, name: str, content: object
    ):
        files = {
            **HOLDING,
            "spend-limit.yaml": [{"by": "o", "at": "t", "ground": "g", "tokens": 9}],
        }
        assert lint.lint(tree.load(build(tmp_path / "ok", files)), None) == []
        found = rules(tmp_path / "bad", {**files, name: content})
        assert found and set(found) == {"record"}, found

    def test_every_given_that_breaks_its_schema_is_a_record_problem(self, tmp_path: Path):
        bad = [
            {"path": "p"},
            {"commit": "0123456789"},
            {"path": "", "commit": "0123456789"},
            {"path": "p", "commit": "0123456789", "extra": 1},
            {"answer": ""},
            {"answer": "a", "path": "p"},
            {"ruling": "r", "by": "stranger", "at": "t"},
            {"ruling": "r", "by": "owner"},
            {"ruling": "", "by": "owner", "at": "t"},
            {"ruling": "r", "by": "owner", "at": ""},
            {},
            "a string",
        ]
        for n, given in enumerate(bad):
            files = {**HOLDING, "q=x/question.yaml": {**QUESTION, "givens": [given]}}
            found = {r for r, _, _ in problems(tmp_path / str(n), files)}
            assert "record" in found, given

    def test_a_run_record_numbered_zero_or_otherwise_odd_is_not_a_run_record(self, tmp_path: Path):
        files = {
            **HOLDING,
            f"{A}/run.work.0.yaml": "junk: [unclosed",
            f"{A}/run.work.01.yaml": "junk: [unclosed",
            f"{A}/run.Work.1.yaml": "junk: [unclosed",
            f"{A}/run.work.1.yml": "junk: [unclosed",
        }
        assert problems(tmp_path, files) == []

    def test_a_run_record_of_a_role_its_directory_does_not_hold_is_refused_by_name(
        self, tmp_path: Path
    ):
        for n, (name, role) in enumerate(
            [("q=x/run.work.1.yaml", "work"), ("q=x/run.accept.1.yaml", "accept")]
        ):
            found = problems(tmp_path / str(n), {**HOLDING, name: run(role, "w")})
            assert [(r, p) for r, p, _ in found] == [("record", name)], found
        for n, (name, role) in enumerate(
            [(f"{A}/run.propose.1.yaml", "propose"), (f"{A}/run.bogus.1.yaml", "bogus")]
        ):
            found = problems(tmp_path / f"a{n}", {**HOLDING, name: run(role, "w")})
            assert [(r, p) for r, p, _ in found] == [("record", name)], found

    def test_a_run_record_that_says_a_role_other_than_its_name_is_refused(self, tmp_path: Path):
        files = {**HOLDING, f"{A}/run.work.2.yaml": run("accept", "w")}
        found = problems(tmp_path, files)
        assert [(r, p, e) for r, p, e in found] == [
            ("record", f"{A}/run.work.2.yaml", "its role is not 'work', as its name says")
        ]

    def test_a_run_record_whose_role_agrees_is_not_refused_for_it(self, tmp_path: Path):
        assert problems(tmp_path, {**HOLDING, f"{A}/run.accept.2.yaml": run("accept", "z")}) == []

    def test_a_run_record_at_the_root_is_not_ratchets(self, tmp_path: Path):
        """The root holds no records but `spend-limit.yaml`; any other file there is left alone."""
        files = {**HOLDING, "run.work.1.yaml": run("work", "w"), "notes.yaml": "[unclosed"}
        assert problems(tmp_path, files) == []

    def test_a_record_that_does_not_parse_is_one_problem_not_two(self, tmp_path: Path):
        for name in ["q=x/question.yaml", f"{A}/answer.yaml", f"{A}/finding.yaml"]:
            found = problems(tmp_path / name.replace("/", "_"), {**HOLDING, name: "[unclosed"})
            assert [(r, p) for r, p, _ in found if p == name] == [("record", name)], (name, found)

    def test_an_own_record_that_is_missing_is_named_at_its_directory(self, tmp_path: Path):
        found = problems(tmp_path, without(HOLDING, f"{A}/answer.yaml"))
        assert ("record", A, "has no answer.yaml") in found

    def test_a_check_and_a_result_are_not_validated_as_records(self, tmp_path: Path):
        files = {**HOLDING, f"{A}/result.json": {"anything": [1, 2, {"at": "all"}]}}
        assert problems(tmp_path, files) == []
        files = {**HOLDING, f"{A}/result.json": [1, 2, 3]}
        assert problems(tmp_path / "2", files) == []


def without(files: Mapping[str, object], name: str) -> Mapping[str, object]:
    return {path: content for path, content in files.items() if path != name}


class TestFindingEvidence:
    def test_a_finding_file_in_a_question_directory_is_not_ratchets_and_needs_no_evidence(
        self, tmp_path: Path
    ):
        files = {**HOLDING, "q=x/finding.yaml": SUPPORTED}
        assert problems(tmp_path, files) == []

    def test_a_check_that_is_not_executable_is_named(self, tmp_path: Path):
        (build(tmp_path / "questions", HOLDING) / A / "check").chmod(0o644)
        found = problems(tmp_path, {})
        assert found == [("finding-evidence", f"{A}/check", "a finding needs an executable check")]

    def test_a_missing_result_is_named_where_it_should_be(self, tmp_path: Path):
        found = problems(tmp_path, without(HOLDING, f"{A}/result.json"))
        assert found == [("finding-evidence", f"{A}/result.json", "a finding needs a result.json")]

    def test_a_check_that_is_there_but_a_directory_is_not_a_check(self, tmp_path: Path):
        files = {**without(HOLDING, f"{A}/check"), f"{A}/check/inner": "x"}
        assert [r for r, _, _ in problems(tmp_path, files)] == ["finding-evidence"]

    def test_no_finding_needs_no_check_and_no_result(self, tmp_path: Path):
        files = {"q=x/question.yaml": QUESTION, f"{A}/answer.yaml": ANSWER}
        assert problems(tmp_path, files) == []

    def test_an_unreadable_finding_still_needs_its_evidence(self, tmp_path: Path):
        files = {
            **without(without(HOLDING, f"{A}/check"), f"{A}/result.json"),
            f"{A}/finding.yaml": "[unclosed",
        }
        assert sorted(rules(tmp_path, files)) == ["finding-evidence", "finding-evidence", "record"]


class TestUnderdefined:
    def test_an_answer_with_sub_questions_and_no_finding_has_nothing_to_wait_for(
        self, tmp_path: Path
    ):
        files = {
            "q=x/question.yaml": QUESTION,
            f"{A}/answer.yaml": ANSWER,
            f"{A}/q=z/question.yaml": QUESTION,
        }
        assert problems(tmp_path, files) == []

    def test_each_open_sub_question_of_a_finding_is_named(self, tmp_path: Path):
        files = {
            **HOLDING,
            f"{A}/q=z/question.yaml": QUESTION,
            f"{A}/q=w/question.yaml": QUESTION,
            **holding(f"{A}/q=v/a=u"),
        }
        found = problems(tmp_path, files)
        assert [(r, p) for r, p, _ in found] == [("underdefined", A)] * 2
        assert sorted(e for _, _, e in found) == [
            "has a finding while its sub-question q=w is open",
            "has a finding while its sub-question q=z is open",
        ]

    def test_a_sub_question_whose_answer_holds_is_answered(self, tmp_path: Path):
        assert problems(tmp_path, {**HOLDING, **holding(f"{A}/q=z/a=v")}) == []

    def test_a_sub_question_whose_answer_only_fails_or_is_broken_is_open(self, tmp_path: Path):
        for n, extra in enumerate(
            [judged(f"{A}/q=z/a=v", REFUTED), judged(f"{A}/q=z/a=v", verdict=BROKEN)]
        ):
            files = {**HOLDING, f"{A}/q=z/question.yaml": QUESTION, **extra}
            assert rules(tmp_path / str(n), files) == ["underdefined"]


class TestVerdictRuns:
    def test_each_missing_part_is_named_once(self, tmp_path: Path):
        found = problems(tmp_path, without(HOLDING, f"{A}/run.work.1.yaml"))
        assert found == [("verdict-runs", A, "a verdict needs a work run")]
        found = problems(tmp_path / "2", without(HOLDING, f"{A}/run.accept.1.yaml"))
        assert found == [("verdict-runs", A, "a verdict needs an accept run")]

    def test_a_verdict_with_nothing_else_names_all_it_lacks(self, tmp_path: Path):
        files: dict[str, object] = {"q=x/question.yaml": QUESTION, f"{A}/answer.yaml": ANSWER}
        files[f"{A}/verdict.yaml"] = ACCEPTED
        assert [e for _, _, e in problems(tmp_path, files)] == [
            "a verdict needs a finding",
            "a verdict needs a work run",
            "a verdict needs an accept run",
        ]

    def test_a_finding_and_both_runs_are_enough_whatever_the_agents_are_called(
        self, tmp_path: Path
    ):
        files = {
            **HOLDING,
            f"{A}/run.work.1.yaml": run("work", "alice"),
            f"{A}/run.accept.1.yaml": run("accept", "bob"),
        }
        assert problems(tmp_path, files) == []

    def test_an_agent_that_both_worked_and_accepted_is_named_once_each(self, tmp_path: Path):
        files = {
            **HOLDING,
            f"{A}/run.work.2.yaml": run("work", "carol"),
            f"{A}/run.accept.2.yaml": run("accept", "carol"),
            f"{A}/run.work.3.yaml": run("work", "dave"),
            f"{A}/run.accept.3.yaml": run("accept", "dave"),
        }
        found = problems(tmp_path, files)
        assert [(r, p, e) for r, p, e in found] == [
            ("verdict-runs", A, "agent 'carol' both worked and accepted"),
            ("verdict-runs", A, "agent 'dave' both worked and accepted"),
        ]

    def test_two_agents_that_never_overlap_are_fine_however_many_runs_there_were(
        self, tmp_path: Path
    ):
        files = {
            **HOLDING,
            f"{A}/run.work.2.yaml": run("work", "w2"),
            f"{A}/run.accept.2.yaml": run("accept", "a2"),
        }
        assert problems(tmp_path, files) == []

    def test_a_run_whose_agent_is_unreadable_still_counts(self, tmp_path: Path):
        files = {**HOLDING, f"{A}/run.work.1.yaml": "[unclosed"}
        found = problems(tmp_path, files)
        assert [r for r, _, _ in found] == ["record"]

    def test_a_directory_with_no_verdict_is_not_asked_for_runs(self, tmp_path: Path):
        files = {"q=x/question.yaml": QUESTION, **worked(A)}
        assert problems(tmp_path, files) == []

    def test_a_finding_that_does_not_parse_still_counts_as_a_finding_for_a_verdict(
        self, tmp_path: Path
    ):
        files = {**HOLDING, f"{A}/finding.yaml": "[unclosed"}
        assert [r for r, _, _ in problems(tmp_path, files)] == ["record"]


class TestGivens:
    @staticmethod
    def with_givens(question: list[object], answer: list[object] | None = None):
        files = {**HOLDING, "q=x/question.yaml": {**QUESTION, "givens": question}}
        if answer is not None:
            files[f"{A}/answer.yaml"] = {**ANSWER, "givens": answer}
        return files

    def test_a_ruling_stands_in_a_root_question_only(self, tmp_path: Path):
        ruling = {"ruling": "r", "by": "owner", "at": "t"}
        assert problems(tmp_path / "1", self.with_givens([ruling])) == []
        found = problems(tmp_path / "2", self.with_givens([], [ruling]))
        assert [(r, p) for r, p, _ in found] == [("givens", A)]
        deep = {
            **HOLDING,
            **holding(f"{A}/q=z/a=v"),
            f"{A}/q=z/question.yaml": {**QUESTION, "givens": [ruling]},
        }
        found = problems(tmp_path / "3", deep)
        assert [(r, p) for r, p, _ in found] == [("givens", f"{A}/q=z")]

    def test_a_ruling_in_an_answer_is_refused_even_beside_a_root_s_own(self, tmp_path: Path):
        ruling = {"ruling": "r", "by": "owner", "at": "t"}
        found = problems(tmp_path, self.with_givens([ruling], [ruling]))
        assert [(r, p) for r, p, _ in found] == [("givens", A)]

    def test_a_ruling_in_an_answer_that_sits_at_the_root_is_refused_too(self, tmp_path: Path):
        ruling = {"ruling": "r", "by": "owner", "at": "t"}
        files = {**HOLDING, "a=top/answer.yaml": {**ANSWER, "givens": [ruling]}}
        found = problems(tmp_path, files)
        assert [(r, p) for r, p, _ in found] == [("shape", "a=top"), ("givens", "a=top")]

    def test_a_file_given_needs_a_repository_to_resolve_in(self, tmp_path: Path):
        commit = commit_all(build(tmp_path / "repo", {"README": "x\n"}), "r")
        given = {"path": "README", "commit": commit}
        found = problems(tmp_path / "1", self.with_givens([given]), tmp_path / "repo")
        assert found == []
        found = problems(tmp_path / "2", self.with_givens([given]), None)
        assert [(r, p) for r, p, _ in found] == [("givens", "q=x")]
        assert found[0][2] == f"given {commit}:README is not in the repository"

    def test_a_file_given_names_its_commit_and_path_when_it_does_not_resolve(self, tmp_path: Path):
        repo = build(tmp_path / "repo", {"README": "x\n"})
        _ = commit_all(repo, "r")
        given = {"path": "NOPE", "commit": "0123456789abcdef"}
        found = problems(tmp_path / "q", self.with_givens([given]), repo)
        assert found == [("givens", "q=x", "given 0123456789abcdef:NOPE is not in the repository")]

    def test_the_given_that_resolves_at_a_commit_is_the_path_at_that_commit(self, tmp_path: Path):
        repo = build(tmp_path / "repo", {"a": "1"})
        first = commit_all(repo, "one")
        _ = build(repo, {"b": "2"})
        _ = commit_all(repo, "two")
        assert (
            problems(tmp_path / "1", self.with_givens([{"path": "a", "commit": first}]), repo) == []
        )
        found = problems(tmp_path / "2", self.with_givens([{"path": "b", "commit": first}]), repo)
        assert [r for r, _, _ in found] == ["givens"]

    def test_an_answer_given_is_resolved_from_the_repository_root_and_must_hold(
        self, tmp_path: Path
    ):
        repo = tmp_path / "repo"
        files = {**HOLDING, **holding("q=w/a=v")}
        files["q=x/question.yaml"] = {**QUESTION, "givens": [{"answer": "questions/q=w/a=v"}]}
        root = tree.load(build(repo / "questions", files))
        assert lint.lint(root, repo) == []
        root = tree.load(build(repo / "questions", {**files, "q=w/a=v/verdict.yaml": BROKEN}))
        found = lint.lint(root, repo)
        assert [(p["rule"], p["error"]) for p in found] == [
            ("givens", "given answer questions/q=w/a=v is not an answer that holds")
        ]

    def test_an_answer_given_that_is_not_an_answer_of_the_tree_is_refused(self, tmp_path: Path):
        repo = tmp_path / "repo"
        for n, name in enumerate(["questions/q=w", "questions/nowhere/a=v", "q=w/a=v", ""]):
            files = {**HOLDING, **holding("q=w/a=v")}
            files["q=x/question.yaml"] = {**QUESTION, "givens": [{"answer": name or "x"}]}
            root = tree.load(build(repo / str(n) / "questions", files))
            found = lint.lint(root, repo / str(n))
            assert [p["rule"] for p in found] == ["givens"], name

    def test_a_question_directory_is_no_answer_though_it_holds_what_would_make_one_hold(
        self, tmp_path: Path
    ):
        repo = tmp_path / "repo"
        files = {**HOLDING, "q=w/question.yaml": QUESTION}
        files |= {"q=w/finding.yaml": SUPPORTED, "q=w/verdict.yaml": ACCEPTED}
        files["q=x/question.yaml"] = {**QUESTION, "givens": [{"answer": "questions/q=w"}]}
        root = tree.load(build(repo / "questions", files))
        found = lint.lint(root, repo)
        assert [(p["rule"], str(p["path"].relative_to(root.path))) for p in found] == [
            ("givens", "q=x")
        ]

    def test_an_answer_given_with_no_repository_is_refused(self, tmp_path: Path):
        files = {**HOLDING, **holding("q=w/a=v")}
        files["q=x/question.yaml"] = {**QUESTION, "givens": [{"answer": "questions/q=w/a=v"}]}
        found = problems(tmp_path, files, None)
        assert [r for r, _, _ in found] == ["givens"]

    def test_givens_of_the_answer_are_checked_as_well_as_the_question_s(self, tmp_path: Path):
        repo = build(tmp_path / "repo", {"README": "x\n"})
        _ = commit_all(repo, "r")
        bad = {"path": "NOPE", "commit": "0123456789abcdef"}
        found = problems(tmp_path / "q", self.with_givens([], [bad]), repo)
        assert [(r, p) for r, p, _ in found] == [("givens", A)]
        found = problems(tmp_path / "r", self.with_givens([bad], [bad]), repo)
        assert [(r, p) for r, p, _ in found] == [("givens", "q=x"), ("givens", A)]

    def test_a_given_that_is_not_a_mapping_is_for_the_schema_not_this_rule(self, tmp_path: Path):
        found = problems(tmp_path, self.with_givens(["junk", 7]))
        assert {r for r, _, _ in found} == {"record"}

    def test_a_given_of_each_kind_is_checked_in_the_same_question(self, tmp_path: Path):
        repo = build(tmp_path / "repo", {"README": "x\n"})
        commit = commit_all(repo, "r")
        givens: list[object] = [
            {"path": "README", "commit": commit},
            {"path": "NOPE", "commit": commit},
            {"answer": "questions/q=w/a=v"},
            {"ruling": "r", "by": "surrogate", "at": "t"},
        ]
        files = {**self.with_givens(givens), **worked("q=w/a=v"), "q=w/question.yaml": QUESTION}
        found = problems(tmp_path / "q", files, repo)
        assert [e for _, _, e in found] == [
            f"given {commit}:NOPE is not in the repository",
            "given answer questions/q=w/a=v is not an answer that holds",
        ]


class TestShapeAndOrder:
    def test_a_directory_in_the_wrong_place_is_named_with_both_kinds(self, tmp_path: Path):
        files = {**HOLDING, "q=x/a=y/a=z/answer.yaml": ANSWER, "a=top/answer.yaml": ANSWER}
        found = problems(tmp_path, files)
        assert [(r, p, e) for r, p, e in found if r == "shape"] == [
            ("shape", "a=top", "a a= directory inside a root directory"),
            ("shape", f"{A}/a=z", "a a= directory inside a a directory"),
        ]

    def test_a_question_under_a_question_is_named(self, tmp_path: Path):
        found = problems(tmp_path, {**HOLDING, "q=x/q=z/question.yaml": QUESTION})
        assert found == [("shape", "q=x/q=z", "a q= directory inside a q directory")]

    def test_problems_are_reported_by_rule_within_a_directory_and_parents_first(
        self, tmp_path: Path
    ):
        files = {
            **without(HOLDING, f"{A}/check"),
            "q=x/q=z/question.yaml": QUESTION,
            "q=a/question.yaml": {"question": "?"},
        }
        found = [(r, p) for r, p, _ in problems(tmp_path, files)]
        assert list(dict.fromkeys(found)) == [  # one line per schema error
            ("record", "q=a/question.yaml"),
            ("shape", "q=x/q=z"),
            ("finding-evidence", f"{A}/check"),
        ]

    def test_each_directory_is_checked_wherever_it_lies(self, tmp_path: Path):
        deep = "q=x/a=y/q=z/a=v/q=u"
        files = {
            "q=x/question.yaml": QUESTION,
            f"{A}/answer.yaml": ANSWER,
            f"{A}/q=z/question.yaml": QUESTION,
            f"{A}/q=z/a=v/answer.yaml": ANSWER,
            f"{deep}/question.yaml": {"question": "?"},
        }
        found = [(r, p) for r, p, _ in problems(tmp_path, files)]
        assert set(found) == {("record", deep + "/question.yaml")}
