"""A package's sources, read from a directory or from git at a revision."""

import io
import subprocess
import tarfile
from collections.abc import Mapping
from pathlib import Path, PurePosixPath

type Sources = tuple[str, Mapping[str, str]]
"""A package's import name, and its modules' sources by path relative to its
root, test code excluded (`is_test_code`)."""

TEST_SUPPORT = frozenset({"testing", "fixtures", "conftest"})
"""Names of modules that hold what tests are written with."""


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
    return root.name, _without_test_code(
        {
            path.relative_to(root).as_posix(): path.read_text()
            for path in sorted(root.rglob("*.py"))
        },
    )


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
            if member.isfile() and member.name.endswith(".py")
        }
    package = PurePosixPath((cwd / path).resolve().as_posix()).name
    return package, _without_test_code(dict(sorted(sources.items())))


def _git(cwd: Path, *args: str) -> bytes:
    return subprocess.run(
        ["git", *args], cwd=cwd, capture_output=True, check=True
    ).stdout


def is_test_code(path: str) -> bool:
    """A test (`*_test.py`, `test_*.py`), or test support by its name
    (`TEST_SUPPORT`), as a module or as a namespace holding it: `testing.py`,
    and `testing/*`. Test code is no part of the design a reader resolves, so
    moving a fixture out of a test changes no score."""
    return any(
        _is_test_by_name(part) for part in PurePosixPath(path).with_suffix("").parts
    )


def _without_test_code(sources: Mapping[str, str]) -> dict[str, str]:
    return {path: text for path, text in sources.items() if not is_test_code(path)}


def _is_test_by_name(name: str) -> bool:
    return name.endswith("_test") or name.startswith("test_") or name in TEST_SUPPORT


def _read_member(tar: tarfile.TarFile, member: tarfile.TarInfo) -> str:
    extracted = tar.extractfile(member)
    assert extracted is not None, member
    return extracted.read().decode()
