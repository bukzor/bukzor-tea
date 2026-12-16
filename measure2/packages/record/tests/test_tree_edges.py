"""How a tree is read from disk and from `HEAD`: digests, modes, symlinks, parse errors.

Added by the mutation pass of unit 026 (`process-trust.kb/mutation-record.md`); each test
fails on a defect planted in `tree.py` or `git.py` that the earlier tests did not notice.
"""

import os
import stat
from collections.abc import Mapping
from pathlib import Path

import pytest

from record import git, tree
from record_trees import QUESTION, build, commit_all
from record_trees import git as run_git


def f(data: str | bytes = b"", mode: tree.Mode = "100644") -> tree.File:
    return tree.File(data.encode() if isinstance(data, str) else data, mode)


class TestDigest:
    BASE = {"q=x/question.yaml": f("a: 1\n"), "q=x/a=y/answer.yaml": f("b: 2\n")}

    def test_it_is_the_same_for_the_same_files_in_any_order(self):
        reordered = dict(reversed(list(self.BASE.items())))
        assert tree.digest_of(self.BASE) == tree.digest_of(reordered)

    @pytest.mark.parametrize(
        "changed",
        [
            pytest.param({"q=x/question.yaml": f("a: 2\n")}, id="content"),
            pytest.param({"q=x/question.yaml": f("a: 1\n", "100755")}, id="mode"),
            pytest.param({"q=x/question.yaml": f("a: 1\n", "120000")}, id="symlink"),
            pytest.param({"q=x/other.yaml": f("a: 1\n")}, id="added"),
            pytest.param({"q=x/a=y/answer.yaml": None}, id="removed"),
        ],
    )
    def test_any_change_to_a_file_or_to_the_set_of_them_changes_it(
        self, changed: Mapping[str, tree.File | None]
    ):
        files = {**self.BASE, **changed}
        files = {k: v for k, v in files.items() if v is not None}
        assert tree.digest_of(files) != tree.digest_of(self.BASE)

    def test_a_renamed_file_changes_it(self):
        renamed = {"q=x/question2.yaml": self.BASE["q=x/question.yaml"], **self.BASE}
        del renamed["q=x/question.yaml"]
        assert tree.digest_of(renamed) != tree.digest_of(self.BASE)

    def test_two_files_with_the_same_content_under_other_names_differ(self):
        assert tree.digest_of({"a": f("x")}) != tree.digest_of({"b": f("x")})

    def test_a_name_cannot_be_traded_for_content(self):
        """Without each part's length, file `a` holding `100644X` is file `a100644` holding `X`."""
        assert tree.digest_of({"a": f("100644X")}) != tree.digest_of({"a100644": f("X")})

    @pytest.mark.parametrize("name", ["run.work.1.yaml", "q=x/a=y/run.accept.12.yaml"])
    def test_run_records_are_left_out_wherever_they_lie(self, name: str):
        before = tree.digest_of(self.BASE)
        assert tree.digest_of({**self.BASE, name: f("saw: nothing\n")}) == before
        assert tree.digest_of({**self.BASE, name: f("saw: more\n")}) == before

    @pytest.mark.parametrize(
        "name", ["run.work.0.yaml", "run.Work.1.yaml", "run.work.01.yaml", "xrun.work.1.yaml"]
    )
    def test_a_file_that_only_looks_like_a_run_record_is_kept(self, name: str):
        assert tree.digest_of({**self.BASE, name: f("x")}) != tree.digest_of(self.BASE)

    def test_a_node_s_digest_covers_everything_beneath_it_but_not_what_is_beside_it(
        self, tmp_path: Path
    ):
        def digests(files: Mapping[str, object]) -> dict[str, str]:
            root = tree.load(build(tmp_path / str(len(files)) / "questions", files))
            return {n.path.name: n.digest for n in tree.walk(root)}

        files = {
            "q=x/question.yaml": QUESTION,
            "q=x/a=y/answer.yaml": "a: 1\n",
            "q=x/a=y/q=z/question.yaml": "b: 1\n",
            "q=w/question.yaml": "c: 1\n",
        }
        base = digests(files)
        deeper = digests({**files, "q=x/a=y/q=z/question.yaml": "b: 2\n"})
        assert deeper["q=z"] != base["q=z"]
        assert deeper["a=y"] != base["a=y"]
        assert deeper["q=x"] != base["q=x"]
        assert deeper["q=w"] == base["q=w"]
        shallower = digests({**files, "q=x/a=y/answer.yaml": "a: 2\n"})
        assert shallower["q=z"] == base["q=z"]
        assert shallower["a=y"] != base["a=y"]


class TestParse:
    def test_directory_kinds_are_named_by_their_prefix(self):
        assert [tree.kind_of(n) for n in ["q=x", "a=y", "q", "a", "xq=x", "xa=y", "x", ""]] == [
            *["q", "a", None, None, None, None, None, None]
        ]

    def test_a_timestamp_stays_a_string(self):
        assert tree.parse("x.yaml", b"at: 2026-12-13\nand: 2026-12-13T10:00:00-06:00\n") == {
            "at": "2026-12-13",
            "and": "2026-12-13T10:00:00-06:00",
        }

    def test_a_json_file_is_json_not_yaml(self):
        assert tree.parse("x.json", b'{"a": [1, 2]}') == {"a": [1, 2]}
        with pytest.raises(ValueError):
            _ = tree.parse("x.json", b"{'a': 1}")  # YAML, not JSON
        with pytest.raises(ValueError):
            _ = tree.parse("x.json", b"a: 1")

    def test_a_yaml_file_that_is_not_yaml_raises_a_value_error(self):
        with pytest.raises(ValueError):
            _ = tree.parse("x.yaml", b"[unclosed")

    def test_a_file_that_is_not_text_raises_a_value_error(self):
        for name in ["x.yaml", "x.json"]:
            with pytest.raises(ValueError):
                _ = tree.parse(name, b"a: \xff\xfe\n")

    def test_a_record_that_does_not_parse_is_unreadable_and_the_rest_are_read(self):
        node = tree.from_files(
            Path("r"),
            {
                "question.yaml": f("a: 1\n"),
                "notes.yaml": f("[unclosed"),
                "result.json": f("{'a': 1}"),
                "bytes.yaml": f(b"\xff\xfe"),
            },
            "q",
        )
        assert node.records == {"question.yaml": {"a": 1}}
        assert sorted(node.unreadable) == ["bytes.yaml", "notes.yaml", "result.json"]

    def test_only_yaml_and_json_files_are_read_as_records(self):
        node = tree.from_files(
            Path("r"),
            {n: f('{"a": 1}\n') for n in ["a.yaml", "b.json", "c.yml", "d.txt", "e", "f.yaml.bak"]},
            "q",
        )
        assert sorted(node.records) == ["a.yaml", "b.json"]
        assert node.files == {"a.yaml", "b.json", "c.yml", "d.txt", "e", "f.yaml.bak"}


class TestFromFiles:
    def test_the_root_reads_only_its_own_records(self):
        files = {"spend-limit.yaml": f("[]\n"), "stray.yaml": f("[unclosed"), "README": f("x")}
        node = tree.from_files(Path("r"), files)
        assert (node.records, node.unreadable) == ({"spend-limit.yaml": []}, {})
        assert node.files == {"spend-limit.yaml", "stray.yaml", "README"}

    def test_a_question_or_an_answer_reads_every_record_in_it(self):
        files = {"spend-limit.yaml": f("[]\n"), "stray.yaml": f("[unclosed")}
        for kind in ["q", "a"]:
            node = tree.from_files(Path("r"), files, kind)  # pyright: ignore[reportArgumentType]
            assert (sorted(node.records), sorted(node.unreadable)) == (
                ["spend-limit.yaml"],
                ["stray.yaml"],
            )

    def test_a_symlink_or_a_file_that_is_not_regular_is_no_file_of_the_node(self):
        files = {
            "notes.yaml": f("target", "120000"),
            "odd.yaml": f(b"", "other"),
            "real.yaml": f("a: 1\n"),
            "tool": f("#!/bin/sh\n", "100755"),
        }
        node = tree.from_files(Path("r"), files, "q")
        assert node.files == {"real.yaml", "tool"}
        assert node.executable == {"tool"}
        assert set(node.records) == {"real.yaml"}

    def test_the_children_are_the_q_and_a_directories_in_path_order(self):
        files = {
            "q=b/question.yaml": f("a: 1\n"),
            "q=a/question.yaml": f("a: 1\n"),
            "a=c/answer.yaml": f("a: 1\n"),
            "scratch/x.yaml": f("[unclosed"),
            "qq=d/question.yaml": f("a: 1\n"),
            "notes/q=e/question.yaml": f("a: 1\n"),
        }
        node = tree.from_files(Path("r"), files)
        assert [(c.path, c.kind) for c in node.children] == [
            (Path("r/a=c"), "a"),
            (Path("r/q=a"), "q"),
            (Path("r/q=b"), "q"),
        ]

    def test_a_node_sees_the_files_of_its_own_directory_and_a_child_those_beneath(self):
        files = {"q=x/question.yaml": f("a: 1\n"), "q=x/a=y/answer.yaml": f("b: 2\n")}
        (q,) = tree.from_files(Path("r"), files).children
        assert q.files == {"question.yaml"}
        assert [c.files for c in q.children] == [frozenset({"answer.yaml"})]


class TestOnDisk:
    def test_an_executable_bit_makes_a_regular_file_executable(self, tmp_path: Path):
        modes = {"u": 0o700, "g": 0o610, "o": 0o601, "none": 0o600}
        for name, mode in modes.items():
            _ = (tmp_path / name).write_text("x")
            (tmp_path / name).chmod(mode)
        got = {n: tree.read_file(tmp_path / n).mode for n in modes}
        assert got == {"u": "100755", "g": "100644", "o": "100644", "none": "100644"}

    def test_a_symlink_is_read_as_its_target_never_followed(self, tmp_path: Path):
        _ = (tmp_path / "real").write_text("content")
        (tmp_path / "link").symlink_to("real")
        (tmp_path / "dangling").symlink_to("nowhere")
        assert tree.read_file(tmp_path / "link") == f("real", "120000")
        assert tree.read_file(tmp_path / "dangling") == f("nowhere", "120000")

    def test_what_cannot_be_read_is_other_and_never_read(self, tmp_path: Path):
        os.mkfifo(tmp_path / "fifo")
        (tmp_path / "dir").mkdir()
        _ = (tmp_path / "locked").write_text("secret")
        (tmp_path / "locked").chmod(0)
        other = f(b"", "other")
        got = [tree.read_file(tmp_path / n) for n in ["fifo", "dir", "missing"]]
        assert got == [other, other, other]
        if os.geteuid() != 0:
            assert tree.read_file(tmp_path / "locked") == other

    def test_every_file_is_listed_by_its_path_with_its_size_and_a_linked_directory_is_a_file(
        self, tmp_path: Path
    ):
        _ = build(tmp_path / "outside", {"secret.yaml": "x: 1\n"})
        _ = build(tmp_path / "t", {"a/b/c.yaml": "12345", "top": "1"})
        (tmp_path / "t/a/dirlink").symlink_to(tmp_path / "outside")
        (tmp_path / "t/a/empty").mkdir()
        sizes = tree.list_files(tmp_path / "t")
        assert sorted(sizes) == ["a/b/c.yaml", "a/dirlink", "top"]
        assert (sizes["a/b/c.yaml"], sizes["top"]) == (5, 1)

    def test_a_file_that_cannot_be_measured_is_listed_with_size_zero(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ):
        _ = build(tmp_path / "t", {"a": "12", "b": "123"})
        real = Path.lstat

        def lstat(self: Path, **kwargs: bool):
            if self.name == "a":
                raise PermissionError(self.name)
            return real(self, **kwargs)

        monkeypatch.setattr(Path, "lstat", lstat)
        assert tree.list_files(tmp_path / "t") == {"a": 0, "b": 3}

    def test_a_tree_read_from_disk_holds_a_linked_directory_as_a_symlink(self, tmp_path: Path):
        _ = build(tmp_path / "outside", {"question.yaml": QUESTION})
        root = build(tmp_path / "questions", {"q=x/question.yaml": QUESTION})
        (root / "q=link").symlink_to(tmp_path / "outside")
        files = tree.read_files(root)
        assert files["q=link"] == f(os.fsencode(tmp_path / "outside"), "120000")
        assert [c.path.name for c in tree.load(root).children] == ["q=x"]

    def test_files_written_are_files_read_modes_and_links_included(self, tmp_path: Path):
        files = {
            "d/plain": f("p"),
            "d/tool": f("#!/bin/sh\n", "100755"),
            "d/link": f("plain", "120000"),
            "top": f(b"\x00\xff\n"),
        }
        tree.write_files(tmp_path / "out", files)
        assert stat.S_IMODE((tmp_path / "out/d/plain").stat().st_mode) == 0o644
        assert stat.S_IMODE((tmp_path / "out/d/tool").stat().st_mode) == 0o755
        assert (tmp_path / "out/d/link").is_symlink()
        assert tree.read_files(tmp_path / "out") == files


class TestFindAndWalk:
    FILES = {
        f"q={q}/{rest}": f("a: 1\n")
        for q in "ab"
        for rest in ["question.yaml", "a=y/answer.yaml", "a=y/q=z/question.yaml"]
    }

    def test_find_finds_a_node_at_any_depth_beneath_any_child(self):
        root = tree.from_files(Path("r"), self.FILES)
        for path in ["r", "r/q=a", "r/q=b", "r/q=b/a=y", "r/q=b/a=y/q=z", "r/q=a/a=y/q=z"]:
            found = tree.find(root, Path(path))
            assert found is not None and found.path == Path(path), path

    def test_find_finds_nothing_that_is_not_there(self):
        root = tree.from_files(Path("r"), self.FILES)
        for path in ["r/q=c", "r/q=b/a=n", "r/q=b/a=y/q=z/a=v", "elsewhere", "r/q=b/question.yaml"]:
            assert tree.find(root, Path(path)) is None, path

    def test_walk_gives_parents_before_children_in_path_order_and_not_the_root(self):
        root = tree.from_files(Path("r"), self.FILES)
        assert [str(n.path) for n in tree.walk(root)] == [
            *["r/q=a", "r/q=a/a=y", "r/q=a/a=y/q=z"],
            *["r/q=b", "r/q=b/a=y", "r/q=b/a=y/q=z"],
        ]


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    return tmp_path / "repo"


class TestCommittedFiles:
    def test_each_file_is_its_mode_and_exact_content_whatever_it_holds(self, repo: Path):
        blobs = {
            "empty": b"",
            "newline": b"\n",
            "lines": b"a\nb\n\n",
            "binary": bytes(range(256)) + b"\n" + bytes(range(256)),
            "looks like a header": b"0123456789abcdef0123456789abcdef01234567 blob 3\nabc\n",
            "last": b"the last blob",
        }
        for name, data in blobs.items():
            _ = (repo / "t" / name).parent.mkdir(parents=True, exist_ok=True)
            _ = (repo / "t" / name).write_bytes(data)
        (repo / "t/last").chmod(0o755)
        _ = commit_all(repo, "blobs")
        got = git.committed_files(repo / "t")
        assert {k: v[1] for k, v in got.items()} == blobs
        assert got["last"][0] == "100755" and got["empty"][0] == "100644"

    def test_a_symlink_is_a_file_of_mode_120000_holding_its_target(self, repo: Path):
        _ = build(repo, {"t/real": "x"})
        (repo / "t/link").symlink_to("real")
        _ = commit_all(repo, "link")
        assert git.committed_files(repo / "t")["link"] == ("120000", b"real")

    def test_paths_are_from_the_root_named_and_nothing_outside_it_is_listed(self, repo: Path):
        _ = build(repo, {"t/sub/a": "1", "t/b": "2", "other/c": "3", "d": "4"})
        _ = commit_all(repo, "files")
        assert sorted(git.committed_files(repo / "t")) == ["b", "sub/a"]
        assert sorted(git.committed_files(repo)) == ["d", "other/c", "t/b", "t/sub/a"]
        assert sorted(git.committed_files(repo / "t/sub")) == ["a"]

    def test_a_submodule_is_not_a_file(self, repo: Path):
        _ = build(repo, {"t/a": "x"})
        first = commit_all(repo, "files")
        _ = run_git(repo, "update-index", "--add", "--cacheinfo", f"160000,{first},t/sub")
        _ = commit_all(repo, "a submodule")
        assert sorted(git.committed_files(repo / "t")) == ["a"]

    def test_what_is_committed_is_what_is_read_not_what_is_on_disk(self, repo: Path):
        _ = build(repo, {"t/a": "committed", "t/gone": "x"})
        _ = commit_all(repo, "files")
        _ = build(repo, {"t/a": "edited", "t/new": "y"})
        (repo / "t/gone").unlink()
        assert {k: v[1] for k, v in git.committed_files(repo / "t").items()} == {
            "a": b"committed",
            "gone": b"x",
        }

    def test_a_directory_that_head_lacks_holds_no_files(self, repo: Path):
        _ = build(repo, {"t/a": "x", "later/b": "y"})
        _ = commit_all(repo, "files")
        (repo / "new").mkdir()
        assert git.committed_files(repo / "new") == {}

    def test_a_repository_with_no_commit_raises(self, repo: Path):
        _ = run_git(repo.parent, "init", "--quiet", str(repo))
        with pytest.raises(AssertionError):
            _ = git.committed_files(repo)

    def test_tree_committed_reads_head_into_nodes(self, repo: Path):
        _ = build(repo, {"q=x/question.yaml": QUESTION, "q=x/run.propose.1.yaml": "{}\n"})
        _ = commit_all(repo, "tree")
        (repo / "q=x/question.yaml").unlink()
        node = tree.committed(repo)
        assert [c.path for c in node.children] == [repo / "q=x"]
        assert sorted(node.children[0].files) == ["question.yaml", "run.propose.1.yaml"]
        assert node.children[0].records["question.yaml"] == QUESTION


class TestGitQuestions:
    def test_toplevel_is_the_work_tree_root(self, repo: Path):
        _ = build(repo, {"sub/a": "x"})
        _ = commit_all(repo, "files")
        assert git.toplevel(repo / "sub") == repo.resolve()

    def test_ignored_names_those_the_ignore_rules_match_tracked_or_not(self, repo: Path):
        _ = build(repo, {".gitignore": "*.log\nsecret/\n", "t/a.log": "x", "t/keep": "y"})
        _ = commit_all(repo, "files")
        assert git.ignored(repo, ["t/a.log", "t/keep", "secret/f", "t/b.log"]) == {
            "t/a.log",
            "secret/f",
            "t/b.log",
        }
        assert git.ignored(repo, ["t/keep"]) == frozenset()
        assert git.ignored(repo, []) == frozenset()

    def test_a_tracked_file_that_the_rules_match_is_still_ignored(self, repo: Path):
        _ = build(repo, {"t/a.log": "x"})
        _ = commit_all(repo, "tracked first")
        _ = build(repo, {".gitignore": "*.log\n"})
        _ = commit_all(repo, "then ignored")
        assert git.ignored(repo, ["t/a.log"]) == {"t/a.log"}

    def test_object_exists_for_a_path_at_a_commit(self, repo: Path):
        _ = build(repo, {"a": "1"})
        first = commit_all(repo, "one")
        _ = build(repo, {"b": "2"})
        second = commit_all(repo, "two")
        assert git.object_exists(repo, first, "a")
        assert not git.object_exists(repo, first, "b")
        assert git.object_exists(repo, second, "b")
        assert not git.object_exists(repo, second, "c")
        assert not git.object_exists(repo, "0123456789abcdef", "a")

    def test_changes_are_every_modify_delete_and_type_change_newest_first_not_additions(
        self, repo: Path
    ):
        _ = build(repo, {"t/q=x/a": "1", "t/q=x/b": "1", "t/q=x/c": "1", "t/q=x/d": "1"})
        _ = build(repo, {"t/other": "1"})
        _ = commit_all(repo, "added")
        _ = build(repo, {"t/q=x/a": "2", "t/q=x/new": "1", "t/other": "2"})
        edit = commit_all(repo, "modify a, add new")
        (repo / "t/q=x/b").unlink()
        delete = commit_all(repo, "delete b")
        (repo / "t/q=x/c").unlink()
        (repo / "t/q=x/c").symlink_to("a")
        typed = commit_all(repo, "c becomes a link")
        (repo / "t/q=x/d").rename(repo / "t/q=x/e")
        renamed = commit_all(repo, "rename d to e")
        got = git.changes(repo / "t", "q=*")
        assert [(c["commit"], c["status"], c["path"].name) for c in got] == [
            (renamed, "D", "d"),
            (typed, "T", "c"),
            (delete, "D", "b"),
            (edit, "M", "a"),
        ]
        assert all(c["path"] == repo / "t/q=x" / c["path"].name for c in got)

    def test_changes_are_found_only_beneath_the_root_and_matching_the_pathspec(self, repo: Path):
        _ = build(repo, {"t/q=x/a": "1", "t/z=x/a": "1", "u/q=x/a": "1"})
        _ = commit_all(repo, "added")
        _ = build(repo, {"t/q=x/a": "2", "t/z=x/a": "2", "u/q=x/a": "2"})
        edit = commit_all(repo, "modified")
        got = git.changes(repo / "t", "q=*")
        assert [(c["commit"], c["status"], c["path"]) for c in got] == [
            (edit, "M", repo / "t/q=x/a")
        ]
        assert [c["path"] for c in git.changes(repo / "u", "z=*")] == []
        assert [c["path"] for c in git.changes(repo, "*")] == [
            repo / "t/q=x/a",
            repo / "t/z=x/a",
            repo / "u/q=x/a",
        ]
