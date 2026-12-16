"""What `ratchet` prints and exits with, and what `record-run` writes, at the edges of `test_cli.py`.

Added by the mutation pass of unit 026 (`process-trust.kb/mutation-record.md`); each test
fails on a defect planted in `cli.py`, `run_record.py` or `schemas.py` that the earlier tests did
not notice.
"""

import datetime
import json
from collections.abc import Mapping
from pathlib import Path
from typing import cast

import pytest
import yaml
from record import cli, lint, schemas, tree
from record_trees import (
    ANSWER,
    QUESTION,
    BROKEN,
    build,
    commit_all,
    holding,
    judged,
    run,
)
from record.run_record import write_run_record
from record.tree import Json

HOLDING = holding("q=x/a=y")
LIMIT = {"by": "owner", "at": "2026-12-13", "ground": "g"}


def jrun(role: str, agent: str, dollars: float | None = None) -> Mapping[str, Json]:
    """`run(...)` typed as the JSON that `write_run_record` takes; the record is the same."""
    return cast(Mapping[str, Json], run(role, agent, dollars=dollars))


def record(tmp_path: Path, files: Mapping[str, object]) -> Path:
    root = build(tmp_path, files)
    _ = commit_all(tmp_path, "tree")
    return root


def ratchet(capsys: pytest.CaptureFixture[str], *argv: str) -> tuple[int, str, str]:
    code = cli.main(list(argv))
    out = capsys.readouterr()
    return code, out.out, out.err


def record_run_argv(*extra: str) -> list[str]:
    return ["--agent", "w2", "--started", "2026-12-13T11:00:00-06:00", "--minutes", "4", *extra]


class TestRecordRun:
    def test_a_propose_run_is_recorded_beside_its_question_with_that_question_s_budget(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ):
        files = {**HOLDING, "q=x/question.yaml": {**QUESTION, "budget-minutes": 12.5}}
        root = record(tmp_path, files)
        code, out, err = ratchet(
            capsys, "--root", str(root), "record-run", f"{root}/q=x", "--role", "propose",
            *record_run_argv("--tokens", "7"),
        )  # fmt: skip
        assert (code, err) == (0, "")
        assert json.loads(out) == {"path": f"{root}/q=x/run.propose.1.yaml"}
        written = yaml.safe_load((root / "q=x/run.propose.1.yaml").read_text())
        assert written["budget-minutes"] == 12.5
        assert (written["role"], written["agent"], written["tokens"], written["minutes"]) == (
            *["propose", "w2", 7, 4.0],
        )

    def test_a_question_that_names_no_budget_gives_the_default(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ):
        root = record(tmp_path, HOLDING)
        argv = ["--root", str(root), "record-run", f"{root}/q=x/a=y", "--role", "accept"]
        code, out, _ = ratchet(capsys, *argv, *record_run_argv("--tokens", "1"))
        assert code == 0
        written = yaml.safe_load(Path(json.loads(out)["path"]).read_text())
        assert written["budget-minutes"] == 30

    def test_the_run_is_stamped_with_when_it_was_recorded_not_when_it_started(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ):
        root = record(tmp_path, HOLDING)
        before = datetime.datetime.now().astimezone()
        argv = ["--root", str(root), "record-run", f"{root}/q=x/a=y", "--role", "accept"]
        _, out, _ = ratchet(capsys, *argv, *record_run_argv("--tokens", "1"))
        written = yaml.safe_load(Path(json.loads(out)["path"]).read_text())
        ended = datetime.datetime.fromisoformat(written["ended"])
        assert written["started"] == "2026-12-13T11:00:00-06:00"
        assert ended.tzinfo is not None
        assert (
            before - datetime.timedelta(seconds=2)
            <= ended
            <= before + datetime.timedelta(minutes=1)
        )

    def test_a_record_that_fails_its_schema_is_refused_and_nothing_is_written(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ):
        root = record(tmp_path, HOLDING)
        for n, bad in enumerate(
            [["--minutes", "-1", "--tokens", "1"], ["--minutes", "1", "--tokens", "-5"]]
        ):
            argv = ["--root", str(root), "record-run", f"{root}/q=x/a=y", "--role", "accept"]
            argv += ["--agent", "a", "--started", "t", *bad]
            code, out, err = ratchet(capsys, *argv)
            assert (code, out) == (1, ""), n
            assert err.startswith("ratchet: $."), err
        assert sorted(p.name for p in (root / "q=x/a=y").glob("run.*")) == [
            "run.accept.1.yaml",
            "run.work.1.yaml",
        ]

    @pytest.mark.parametrize(
        ("directory", "role"),
        [
            pytest.param("q=x", "accept", id="accept-at-a-question"),
            pytest.param("q=x/a=y", "propose", id="propose-at-an-answer"),
            pytest.param("", "propose", id="at-the-root"),
        ],
    )
    def test_a_role_is_recorded_only_where_its_directory_holds_it(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str], directory: str, role: str
    ):
        root = record(tmp_path, HOLDING)
        target = f"{root}/{directory}".rstrip("/")
        code, out, err = ratchet(
            capsys, "--root", str(root), "record-run", target, "--role", role,
            *record_run_argv("--tokens", "1"),
        )  # fmt: skip
        assert (code, out) == (1, "")
        assert err == f"ratchet: {target}: a {role} run is not recorded here\n"

    def test_a_role_that_is_none_of_the_three_is_refused_by_the_parser(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ):
        root = record(tmp_path, HOLDING)
        with pytest.raises(SystemExit) as stopped:
            _ = cli.main(
                [
                    "--root",
                    str(root),
                    "record-run",
                    f"{root}/q=x",
                    "--role",
                    "boss",
                    *record_run_argv("--tokens", "1"),
                ]
            )
        assert stopped.value.code == 2
        assert "invalid choice: 'boss'" in capsys.readouterr().err

    def test_the_numbering_continues_after_the_records_that_are_there(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ):
        root = record(tmp_path, {**HOLDING, "q=x/a=y/run.work.2.yaml": run("work", "w")})
        argv = ["--root", str(root), "record-run", f"{root}/q=x/a=y", "--role", "work"]
        _, out, _ = ratchet(capsys, *argv, *record_run_argv("--tokens", "1"))
        assert json.loads(out) == {"path": f"{root}/q=x/a=y/run.work.3.yaml"}


class TestWriteRunRecord:
    def test_runs_are_numbered_from_one_for_each_role_and_never_overwrite(self, tmp_path: Path):
        (tmp_path / "d").mkdir()
        directory = tmp_path / "d"
        first = write_run_record(directory, jrun("work", "a"))
        second = write_run_record(directory, jrun("work", "b"))
        other = write_run_record(directory, jrun("accept", "c"))
        assert [p.name for p in (first, second, other)] == [
            *["run.work.1.yaml", "run.work.2.yaml", "run.accept.1.yaml"],
        ]
        assert yaml.safe_load(first.read_text())["agent"] == "a"
        assert yaml.safe_load(second.read_text())["agent"] == "b"

    def test_the_next_number_is_the_first_not_in_use_not_one_past_the_last(self, tmp_path: Path):
        _ = build(tmp_path, {"run.work.1.yaml": "x: 1\n", "run.work.3.yaml": "x: 1\n"})
        assert write_run_record(tmp_path, jrun("work", "a")).name == "run.work.2.yaml"
        assert write_run_record(tmp_path, jrun("work", "a")).name == "run.work.4.yaml"

    def test_a_number_the_caller_names_taken_is_skipped_though_no_file_is_there(
        self, tmp_path: Path
    ):
        taken = {"run.work.1.yaml", "run.work.2.yaml"}
        path = write_run_record(tmp_path, jrun("work", "a"), taken=taken)
        assert path.name == "run.work.3.yaml"
        assert (
            write_run_record(tmp_path, jrun("accept", "a"), taken=taken).name == "run.accept.1.yaml"
        )

    def test_a_path_the_caller_names_is_where_it_is_written(self, tmp_path: Path):
        target = tmp_path / "somewhere.yaml"
        assert write_run_record(tmp_path, jrun("work", "a"), path=target) == target
        assert not (tmp_path / "run.work.1.yaml").exists()
        assert yaml.safe_load(target.read_text()) == dict(jrun("work", "a"))

    def test_the_keys_are_written_in_the_order_given(self, tmp_path: Path):
        path = write_run_record(tmp_path, jrun("work", "a", dollars=1.0))
        keys = list(yaml.safe_load(path.read_text()))
        assert keys == list(jrun("work", "a", dollars=1.0))
        assert path.read_text().startswith("role: work\nagent: a\n")

    def test_a_record_that_fails_its_schema_is_not_written(self, tmp_path: Path):
        for bad in [
            {**jrun("work", "a"), "tokens": -1},
            {**jrun("work", "a"), "extra": 1},
            {"role": "work"},
        ]:
            with pytest.raises(AssertionError):
                _ = write_run_record(tmp_path, bad)  # pyright: ignore[reportArgumentType]
        assert list(tmp_path.iterdir()) == []


class TestOutput:
    def test_paths_are_shown_from_where_the_tree_was_named(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
    ):
        _ = record(tmp_path / "questions", HOLDING)
        monkeypatch.chdir(tmp_path)
        for root_arg in ["questions", "./questions/", "questions/../questions", "."]:
            if root_arg == ".":
                monkeypatch.chdir(tmp_path / "questions")
            _, out, _ = ratchet(capsys, "--root", root_arg, "status")
            shown = [json.loads(line)["path"] for line in out.splitlines()]
            prefix = "" if root_arg == "." else "questions/"
            assert shown == [f"{prefix}q=x", f"{prefix}q=x/a=y"], root_arg

    def test_the_default_root_is_questions_beneath_where_it_is_run(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
    ):
        _ = record(tmp_path / "questions", HOLDING)
        monkeypatch.chdir(tmp_path)
        _, out, _ = ratchet(capsys, "status")
        assert [json.loads(line)["path"] for line in out.splitlines()] == [
            "questions/q=x",
            "questions/q=x/a=y",
        ]

    def test_a_row_is_one_json_line_with_its_fields_in_the_order_they_are_built(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ):
        root = record(tmp_path, {"q=x/question.yaml": QUESTION, "q=x/a=y/answer.yaml": ANSWER})
        _, out, _ = ratchet(capsys, "--root", str(root), "next")
        assert out == f'{{"action": "work", "role": "work", "path": "{root}/q=x/a=y"}}\n'
        _, out, _ = ratchet(capsys, "--root", str(root), "status")
        assert out.splitlines()[1] == f'{{"path": "{root}/q=x/a=y", "state": "proposed"}}'

    def test_next_names_the_role_that_does_each_action_not_the_action(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ):
        files = {
            "q=x/question.yaml": {**QUESTION, "result-form": None},
            "q=x/a=y/answer.yaml": ANSWER,
        }
        _, out, _ = ratchet(capsys, "--root", str(record(tmp_path, files)), "next")
        assert [(r["action"], r["role"]) for r in map(json.loads, out.splitlines())] == [
            ("decompose", "work")
        ]

    def test_a_run_record_that_is_not_a_mapping_is_a_row_of_its_path(self):
        node = tree.from_files(Path("r"), {"run.work.1.yaml": tree.File(b"[1, 2]\n")}, "a")
        assert cli.run_row(node, "run.work.1.yaml", str) == {"path": "r/run.work.1.yaml"}

    def test_runs_lists_every_record_of_every_directory_in_order(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ):
        files = {
            **HOLDING,
            "q=x/run.propose.1.yaml": run("propose", "p"),
            "q=x/a=y/run.work.2.yaml": run("work", "w2"),
        }
        root = record(tmp_path, files)
        _, out, _ = ratchet(capsys, "--root", str(root), "runs")
        assert [
            (r["path"].removeprefix(f"{root}/"), r["agent"])
            for r in map(json.loads, out.splitlines())
        ] == [
            *[("q=x/run.propose.1.yaml", "p"), ("q=x/a=y/run.accept.1.yaml", "acceptor")],
            *[("q=x/a=y/run.work.1.yaml", "worker"), ("q=x/a=y/run.work.2.yaml", "w2")],
        ]


class TestExits:
    @pytest.mark.parametrize(
        ("limit", "code"),
        [
            pytest.param({"tokens": 199}, 1, id="tokens-already-passed"),
            pytest.param({"tokens": 200}, 1, id="tokens-reached"),
            pytest.param({"tokens": 201}, 0, id="tokens-one-left"),
            pytest.param({"dollars": 0}, 1, id="no-dollars"),
            pytest.param({"dollars": 0.001}, 0, id="a-dollar-fraction-left"),
        ],
    )
    def test_spend_exits_one_exactly_when_nothing_remains(
        self,
        tmp_path: Path,
        capsys: pytest.CaptureFixture[str],
        limit: Mapping[str, object],
        code: int,
    ):
        files = {**HOLDING, "spend-limit.yaml": [{**LIMIT, **limit}]}
        got, out, _ = ratchet(capsys, "--root", str(record(tmp_path, files)), "spend")
        assert got == code
        assert json.loads(out)["unit"] in ("tokens", "dollars")

    def test_spend_prints_the_row_and_exits_one_with_no_limit(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ):
        code, out, _ = ratchet(capsys, "--root", str(record(tmp_path, HOLDING)), "spend")
        assert code == 1
        assert json.loads(out) == {
            **{"unit": None, "limit": None, "spent": 200, "remaining": None},
            **{"tokens": 200, "dollars": 0, "uncosted": 2},
        }

    def test_edits_after_acceptance_exits_zero_when_nothing_but_additions(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ):
        root = record(tmp_path, HOLDING)
        _ = build(root, {"q=x/a=y/notes.yaml": ["more"]})
        _ = commit_all(tmp_path, "an addition")
        assert ratchet(capsys, "--root", str(root), "edits-after-acceptance") == (0, "", "")

    def test_edits_after_acceptance_reads_the_record_as_committed_and_only_beneath_q_directories(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ):
        root = record(
            tmp_path, {**HOLDING, "spend-limit.yaml": [{**LIMIT, "tokens": 1}], "README": "a\n"}
        )
        _ = build(root, {"README": "b\n", "spend-limit.yaml": [{**LIMIT, "tokens": 2}]})
        _ = commit_all(tmp_path, "edits outside q=")
        assert ratchet(capsys, "--root", str(root), "edits-after-acceptance") == (0, "", "")
        _ = build(root, {"q=x/question.yaml": {**QUESTION, "question": "changed"}})
        assert ratchet(capsys, "--root", str(root), "edits-after-acceptance") == (0, "", "")
        _ = commit_all(tmp_path, "an edit")
        code, out, _ = ratchet(capsys, "--root", str(root), "edits-after-acceptance")
        assert code == 1
        assert [json.loads(line)["status"] for line in out.splitlines()] == ["M"]

    def test_lint_resolves_a_file_given_in_the_repository_the_tree_is_in(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ):
        repo = build(tmp_path, {"README": "given\n"})
        commit = commit_all(repo, "a file to give")
        given = {"path": "README", "commit": commit}
        files = {**HOLDING, "q=x/question.yaml": {**QUESTION, "givens": [given]}}
        root = build(tmp_path / "questions", files)
        _ = commit_all(tmp_path, "tree")
        assert ratchet(capsys, "--root", str(root), "lint") == (0, "", "")
        broken = {
            **HOLDING,
            "q=x/question.yaml": {**QUESTION, "givens": [{**given, "path": "NOPE"}]},
        }
        _ = build(root, broken)
        _ = commit_all(tmp_path, "now broken")
        code, out, _ = ratchet(capsys, "--root", str(root), "lint")
        assert (code, [json.loads(line)["rule"] for line in out.splitlines()]) == (1, ["givens"])

    def test_a_tree_that_lint_fails_still_has_a_status_and_a_next(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ):
        files = {
            **judged("q=x/a=y", verdict=BROKEN),
            "q=x/question.yaml": {"question": "?"},
            "q=x/a=y/stray/q=z/question.yaml": "",
        }
        root = record(tmp_path, files)
        assert ratchet(capsys, "--root", str(root), "lint")[0] == 1
        assert ratchet(capsys, "--root", str(root), "status")[0] == 0
        code, out, _ = ratchet(capsys, "--root", str(root), "next")
        assert (code, [json.loads(line)["action"] for line in out.splitlines()]) == (0, ["propose"])


class TestSchemasAreStrictAboutNumbers:
    @pytest.mark.parametrize(
        "bad", [float("inf"), float("-inf"), float("nan"), True, "5", None, [5]]
    )
    def test_a_number_field_takes_only_a_finite_number(self, bad: object):
        def valid(instance: object) -> bool:
            return schemas.validator("run").is_valid(cast(Json, instance))

        assert valid(run("work", "w"))
        assert not valid({**run("work", "w"), "minutes": bad})
        assert not valid({**run("work", "w"), "budget-minutes": bad})
        assert not valid({**run("work", "w"), "tokens": bad})

    def test_the_schemas_are_the_whole_of_the_directory(self):
        names = {
            p.name.removesuffix(".jsonschema.yaml")
            for p in schemas.SCHEMAS.glob("*.jsonschema.yaml")
        }
        assert names == {
            "answer",
            "finding",
            "given",
            "need",
            "notes",
            "question",
            "run",
            "spend-limit",
            "verdict",
        }
        for name in names - {"given"}:
            _ = schemas.validator(name)
        assert lint.RECORDS["a"] >= {"answer.yaml", "finding.yaml", "verdict.yaml", "notes.yaml"}
