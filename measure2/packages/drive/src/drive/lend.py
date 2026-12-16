"""The git directory a box lends a run: the objects its file givens name, and nothing else."""

from __future__ import annotations

import subprocess
from collections.abc import Iterable, Sequence
from pathlib import Path

from record import isolated_git
from record.git import git


def lend(repo: Path, dest: Path, givens: Iterable[tuple[str, str]]) -> None:
    """Make `dest` a git directory that holds, of `repo`'s objects, only what resolves each
    `(path, commit)` given: the commit, the trees on the path, and the file.

    `git show COMMIT:PATH` then works for each given, and for nothing else. A given named by
    a ref (`HEAD`, a branch) resolves as it is named: the ref is made in `dest`, pointing
    where it points in `repo` now. A given that does not resolve in `repo` lends nothing.
    """
    _ = subprocess.run(
        ["git", "init", "--quiet", "--bare", str(dest)], env=isolated_git.environ(), check=True
    )
    oids: set[str] = set()
    refs: list[tuple[list[str], str]] = []
    for path, commit in givens:
        found = given_objects(repo, path, commit)
        if found is None:
            continue
        oids.update(found)
        ref = git(repo, "rev-parse", "--symbolic-full-name", commit).stdout.strip()
        if commit == "HEAD":
            refs.append((["--no-deref", "HEAD"], found[0]))
        elif ref.startswith("refs/"):
            refs.append(([ref], found[0]))
    if oids:
        pack = subprocess.run(
            ["git", "-C", str(repo), "pack-objects", "--stdout", "-q"],
            input="".join(f"{oid}\n" for oid in sorted(oids)).encode(),
            capture_output=True,
            check=True,
        ).stdout
        _ = subprocess.run(
            ["git", "--git-dir", str(dest), "unpack-objects", "-q"], input=pack, check=True
        )
    for args, oid in refs:
        _ = subprocess.run(["git", "--git-dir", str(dest), "update-ref", *args, oid], check=True)
    _ = subprocess.run(["git", "--git-dir", str(dest), "config", "core.bare", "false"], check=True)


def given_objects(repo: Path, path: str, commit: str) -> Sequence[str] | None:
    """The commit `commit` names in `repo`, the trees on `path` in it, and the file at `path`,
    by object id, commit first; None if any of them is missing, or a name could be an option."""
    if commit.startswith("-"):
        return None
    names = [f"{commit}^{{commit}}", f"{commit}^{{tree}}"]
    parts = path.strip("/").split("/")
    names += [f"{commit}:{'/'.join(parts[:n])}" for n in range(1, len(parts) + 1)]
    done = git(repo, "rev-parse", *names)
    found = done.stdout.split()
    return found if done.returncode == 0 and len(found) == len(names) else None
