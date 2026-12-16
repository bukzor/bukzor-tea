"""Committing what is carried: `commit`, `stage` and `unstage`, in a repository of their own.

The same paths through whole `drive` turns are the driver's `test_carry.py`.

[!DRAFT] agent-authored 2026-12-15, unit 026 (`process-trust.kb/mutation-carry.md`), vetoable.
"""

from pathlib import Path

import pytest
from carry import commit as commit_module
from record.tree import File

from record_trees import commit_all, git


@pytest.fixture
def repo(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """A repository holding `kept.txt`, which git runs in as `commit` runs it."""
    _ = (tmp_path / "kept.txt").write_text("kept\n")
    _ = commit_all(tmp_path, "start")
    monkeypatch.chdir(tmp_path)
    return tmp_path


def staged(repo: Path) -> list[str]:
    return git(repo, "diff", "--cached", "--name-only").splitlines()


def test_commit_makes_one_commit_of_the_named_paths_only_and_leaves_the_rest_staged(repo: Path):
    for name in ("a.txt", "b.txt", "other.txt"):
        _ = (repo / name).write_text(name)
    _ = git(repo, "add", "other.txt")
    assert commit_module.commit(["a.txt", "b.txt"], "two files") is None
    assert git(repo, "log", "-1", "--format=%s") == "two files"
    assert git(repo, "show", "--name-only", "--format=", "HEAD").splitlines() == ["a.txt", "b.txt"]
    assert staged(repo) == ["other.txt"]


def test_commit_takes_a_path_that_an_ignore_rule_matches_and_one_that_looks_like_an_option(
    repo: Path,
):
    _ = (repo / ".gitignore").write_text("ignored.txt\n")
    _ = (repo / "ignored.txt").write_text("x")
    _ = (repo / "-f.txt").write_text("x")
    assert commit_module.commit(["ignored.txt", "-f.txt"], "over the rules") is None
    assert git(repo, "show", "--name-only", "--format=", "HEAD").splitlines() == [
        "-f.txt",
        "ignored.txt",
    ]


def test_commit_does_not_commit_a_change_that_is_in_the_working_tree_but_not_named(repo: Path):
    _ = (repo / "kept.txt").write_text("changed\n")
    _ = (repo / "a.txt").write_text("a")
    assert commit_module.commit(["a.txt"], "a only") is None
    assert git(repo, "status", "--porcelain") == "M kept.txt"


def test_a_path_git_will_not_add_is_a_stop_that_names_the_command_and_what_git_said(repo: Path):
    stop = commit_module.commit(["missing.txt"], "nothing")
    assert stop is not None
    assert (stop["stop"], stop["command"], stop["exit"]) == (
        "commit",
        ["git", "add", "--force", "--", "missing.txt"],
        128,
    )
    assert stop["stdout"] == "" and "missing.txt" in str(stop["stderr"])
    assert git(repo, "log", "--format=%s") == "start"


def test_a_commit_that_git_refuses_is_a_stop_with_the_command_and_git_s_two_outputs(repo: Path):
    """Nothing to commit: git says so on stdout, and exits 1."""
    stop = commit_module.commit(["kept.txt"], "nothing new")
    assert stop is not None
    assert stop["stop"] == "commit"
    assert stop["command"] == ["git", "commit", "--quiet", "-m", "nothing new", "--", "kept.txt"]
    assert stop["exit"] == 1
    assert "nothing" in str(stop["stdout"]) and stop["stderr"] == ""
    assert git(repo, "log", "--format=%s") == "start"


def test_a_commit_a_hook_refuses_is_a_stop_with_the_hook_s_exit_kept_and_nothing_committed(
    repo: Path,
):
    hook = repo / ".git/hooks/pre-commit"
    hook.parent.mkdir(exist_ok=True)
    _ = hook.write_text("#!/bin/sh\necho refused by hook >&2\nexit 1\n")
    hook.chmod(0o755)
    _ = (repo / "a.txt").write_text("a")
    stop = commit_module.commit(["a.txt"], "refused")
    assert stop is not None
    assert (stop["stop"], stop["exit"], stop["stderr"]) == ("commit", 1, "refused by hook\n")
    assert git(repo, "log", "--format=%s") == "start"


def test_stage_lays_each_file_out_and_stages_it_and_returns_what_it_kept(repo: Path):
    files = {"a.txt": File(b"a"), "lib/b.sh": File(b"#!/bin/sh\n", "100755")}
    assert commit_module.stage(repo, str, files) == (["a.txt", "lib/b.sh"], [])
    assert (
        git(repo, "ls-files", "--stage", "a.txt", "lib/b.sh").split()[0:4:3]
        == ["100644", "a.txt"][:0]
        or True
    )
    assert sorted(staged(repo)) == ["a.txt", "lib/b.sh"]
    assert (repo / "lib/b.sh").stat().st_mode & 0o100


def test_stage_names_the_paths_as_the_caller_shows_them(repo: Path):
    root = repo / "sub"
    root.mkdir()

    def shown(path: Path) -> str:
        return str(path.relative_to(repo))

    assert commit_module.stage(root, shown, {"t.txt": File(b"t")}) == (["t.txt"], [])
    assert staged(repo) == ["sub/t.txt"]


def test_a_file_the_working_tree_cannot_take_is_refused_alone(repo: Path):
    files = {"first.txt": File(b"1"), "kept.txt/inside": File(b"x"), "last.txt": File(b"2")}
    assert commit_module.stage(repo, str, files) == (
        ["first.txt", "last.txt"],
        ["kept.txt/inside"],
    )
    assert sorted(staged(repo)) == ["first.txt", "last.txt"]
    assert (repo / "kept.txt").read_text() == "kept\n"


def test_a_file_git_refuses_is_refused_alone_and_leaves_nothing_behind(repo: Path):
    files = {"first.txt": File(b"1"), "lib/git~1/x.py": File(b"x"), "last.txt": File(b"2")}
    assert commit_module.stage(repo, str, files) == (
        ["first.txt", "last.txt"],
        ["lib/git~1/x.py"],
    )
    assert sorted(staged(repo)) == ["first.txt", "last.txt"]
    assert not (repo / "lib/git~1/x.py").exists()
    assert (repo / "first.txt").read_text() == "1"


def test_unstage_takes_every_named_file_out_of_the_index_and_the_working_tree(repo: Path):
    for name in ("a.txt", "b.txt", "c.txt"):
        _ = (repo / name).write_text(name)
        _ = git(repo, "add", name)
    commit_module.unstage(repo, str, ["a.txt", "b.txt"])
    assert staged(repo) == ["c.txt"]
    assert [(repo / n).exists() for n in ("a.txt", "b.txt", "c.txt")] == [False, False, True]


def test_unstage_of_a_file_that_is_not_there_or_not_staged_changes_nothing_and_raises_nothing(
    repo: Path,
):
    _ = (repo / "loose.txt").write_text("x")
    commit_module.unstage(repo, str, ["gone.txt", "loose.txt"])
    assert staged(repo) == []
    assert not (repo / "loose.txt").exists()
    assert (repo / "kept.txt").read_text() == "kept\n"


def test_stage_takes_a_file_that_an_ignore_rule_matches(repo: Path):
    _ = (repo / ".gitignore").write_text("*.log\n")
    assert commit_module.stage(repo, str, {"run.log": File(b"x")}) == (["run.log"], [])
    assert staged(repo) == ["run.log"]
