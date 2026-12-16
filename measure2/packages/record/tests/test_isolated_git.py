"""A repository made with `isolated_git` reads none of the owner's git configuration.

[!DRAFT] agent-authored 2026-12-16, unit 027 of the trust plan, vetoable.
"""

from __future__ import annotations

import subprocess
from pathlib import Path

import pytest
from record import isolated_git


def run(repo: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(repo), *args],
        env=isolated_git.environ(),
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()


def test_a_repository_made_with_it_keeps_its_own_git_directory_and_runs_no_hook(tmp_path: Path):
    _ = subprocess.run(
        ["git", "init", "-q", str(tmp_path / "r")], env=isolated_git.environ(), check=True
    )
    repo = tmp_path / "r"
    (repo / "f").write_text("x")
    _ = run(repo, "add", "f")
    _ = run(repo, "commit", "-qm", "m")
    assert (repo / ".git").is_dir() and not (repo / ".git").is_symlink()
    assert not (repo / ".git/hooks").exists()
    assert run(repo, "symbolic-ref", "--short", "HEAD") == "main"
    assert run(repo, "log", "-1", "--format=%an <%ae>") == "measure2 <measure2@localhost>"


def test_a_clone_made_with_it_has_no_hook_either(tmp_path: Path):
    source = tmp_path / "s"
    _ = subprocess.run(["git", "init", "-q", str(source)], env=isolated_git.environ(), check=True)
    _ = subprocess.run(
        ["git", "clone", "-q", str(source), str(tmp_path / "c")],
        env=isolated_git.environ(),
        check=True,
    )
    assert not (tmp_path / "c/.git/hooks").exists()


def test_entries_added_are_those_new_since_before_but_not_another_session_s(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    monkeypatch.setattr(isolated_git, "STORE", tmp_path)
    (tmp_path / "-old").mkdir()
    before = isolated_git.entries()
    assert before == {"-old"}
    mine = "-tmp-measure2-suite-abcd1234"
    (tmp_path / f"{mine}-pytest-of-u-pytest-0-t0-repo").mkdir()
    (tmp_path / "-tmp-measure2-suite-zzzz9999-pytest-of-u-pytest-0-t0-repo").mkdir()
    (tmp_path / "-home-u-trash-2026-12-16T000000-1").mkdir()
    (tmp_path / "-old").rmdir()  # a prune beside this session hides no growth
    assert isolated_git.added(before, "/tmp/measure2-suite-abcd1234") == [
        "-home-u-trash-2026-12-16T000000-1",
        f"{mine}-pytest-of-u-pytest-0-t0-repo",
    ]


def test_with_no_store_there_is_nothing_to_have_added(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    monkeypatch.setattr(isolated_git, "STORE", tmp_path / "none")
    assert isolated_git.entries() is None
    assert isolated_git.added(None) == []
