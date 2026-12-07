"""A package's sources, read from a directory or from git at a revision."""

import io
import subprocess
import tarfile
from collections.abc import Mapping
from pathlib import Path, PurePosixPath

type Sources = tuple[str, Mapping[str, str]]
"""A package's import name, and its modules' sources by path relative to its
root, tests (`*_test.py`) excluded."""


def read_tree(spec: str, cwd: Path) -> Sources:
    """`spec` is a directory, or `REV:PATH` as git reads it from `cwd`: `PATH`
    is relative to the repository's root unless it starts `./` or `../`. A
    directory that exists is read as a directory, even with a `:` in its
    name."""
    if (cwd / spec).is_dir():
        return read_directory(cwd / spec)
    else:
        return read_revision(spec, cwd)


def read_directory(directory: Path) -> Sources:
    """The package's import name is the directory's name."""
    root = directory.resolve()
    return root.name, {
        path.relative_to(root).as_posix(): path.read_text()
        for path in sorted(root.rglob("*.py"))
        if _is_module(path.name)
    }


def read_revision(spec: str, cwd: Path) -> Sources:
    """The package's import name is the last component of `PATH`."""
    revision, sep, path = spec.partition(":")
    assert sep and revision and path, spec
    # `git archive` in a subdirectory keeps only that subdirectory of the tree
    # it is given, so it is run at the top, on the tree `spec` names from `cwd`.
    top, tree = _git(cwd, "rev-parse", "--show-toplevel", spec).split()
    archive = _git(Path(top.decode()), "archive", "--format=tar", tree.decode())
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
        sources = {
            member.name: _read_member(tar, member)
            for member in tar.getmembers()
            if member.isfile() and _is_module(PurePosixPath(member.name).name)
        }
    package = PurePosixPath((cwd / path).resolve().as_posix()).name
    return package, dict(sorted(sources.items()))


def _git(cwd: Path, *args: str) -> bytes:
    return subprocess.run(
        ["git", *args], cwd=cwd, capture_output=True, check=True
    ).stdout


def _is_module(name: str) -> bool:
    return name.endswith(".py") and not name.endswith("_test.py")


def _read_member(tar: tarfile.TarFile, member: tarfile.TarInfo) -> str:
    extracted = tar.extractfile(member)
    assert extracted is not None, member
    return extracted.read().decode()
