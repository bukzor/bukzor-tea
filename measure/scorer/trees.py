"""A package's sources, read from a directory or from git at a revision."""

import ast
import io
import subprocess
import tarfile
from collections.abc import Iterator, Mapping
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
        root.name,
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
    return package, _without_test_code(package, dict(sorted(sources.items())))


def _git(cwd: Path, *args: str) -> bytes:
    return subprocess.run(
        ["git", *args], cwd=cwd, capture_output=True, check=True
    ).stdout


def is_test_code(package: str, sources: Mapping[str, str]) -> frozenset[str]:
    """The paths of test code: a test (`*_test.py`, `test_*.py`), test support
    by its name (`TEST_SUPPORT`), and a module that imports test code, since
    the code a package ships never does. Test code is no part of the design a
    reader resolves, so moving a fixture out of a test changes no score."""
    dotted = {path: _dotted(package, path) for path in sources}
    test = {path for path in sources if _is_test_by_name(PurePosixPath(path).stem)}
    imports = {
        path: frozenset(_imports(dotted[path], path.endswith("__init__.py"), text))
        for path, text in sources.items()
    }
    while added := {
        path
        for path in sources
        if path not in test and imports[path] & {dotted[t] for t in test}
    }:
        test |= added
    return frozenset(test)


def _without_test_code(package: str, sources: Mapping[str, str]) -> dict[str, str]:
    test = is_test_code(package, sources)
    return {path: text for path, text in sources.items() if path not in test}


def _is_test_by_name(stem: str) -> bool:
    return stem.endswith("_test") or stem.startswith("test_") or stem in TEST_SUPPORT


def _dotted(package: str, path: str) -> str:
    parts = PurePosixPath(path).with_suffix("").parts
    if parts[-1] == "__init__":
        parts = parts[:-1]
    return ".".join((package, *parts))


def _imports(module: str, is_package: bool, text: str) -> Iterator[str]:
    """The dotted names a module imports, and each name it imports from a
    module, as a submodule it may be. In a package's `__init__`, `.` is the
    package itself."""
    here = module.split(".")
    for node in ast.walk(ast.parse(text)):
        match node:
            case ast.Import(names=names):
                yield from (alias.name for alias in names)
            case ast.ImportFrom(module=name, names=names, level=level):
                base = here[: len(here) - level + is_package] if level else []
                origin = ".".join([*base, *([name] if name else [])])
                yield origin
                yield from (f"{origin}.{alias.name}" for alias in names)
            case _:
                pass


def _read_member(tar: tarfile.TarFile, member: tarfile.TarInfo) -> str:
    extracted = tar.extractfile(member)
    assert extracted is not None, member
    return extracted.read().decode()
