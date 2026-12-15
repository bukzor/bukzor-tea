"""Read a record tree into plain values, from a commit or from disk; nothing else here reads files.

The record is the tree as committed at `HEAD` (`committed`): lint, the derived
state, `next` and the spend read it, never the working tree. `load` reads a
directory on disk as it stands, for a tree no commit holds yet.

The tree's root holds `q=<slug>/` directories and `spend-limit.yaml`. A `q=`
directory holds a question's records and its `a=` directories; an `a=`
directory holds an answer's records and its `q=` directories.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import stat
from collections.abc import Iterator, Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from typing import Literal

import yaml
from yaml.composer import ComposerError

from . import git

type Kind = Literal["root", "q", "a"]
type Json = str | int | float | bool | None | Sequence[Json] | Mapping[str, Json]
type Mode = Literal["100644", "100755", "120000", "other"]
# A tree's files by their path beneath its root, as git writes paths (`q=x/a=y/check`).
type Files = Mapping[str, File]

ROOT_RECORDS = frozenset({"spend-limit.yaml"})
# A run record's file name; `lint.RUN` is the same pattern.
RUN_RECORD = re.compile(r"run\.(?P<role>[a-z]+)\.[1-9][0-9]*\.yaml")


@dataclass(frozen=True)
class File:
    """A file's content and its git mode: regular, executable, a symlink (`data` is its
    target), or `other` (a fifo, a socket, a device, or a file that cannot be read: never
    read, `data` is empty)."""

    data: bytes
    mode: Mode = "100644"


class _Loader(yaml.SafeLoader):
    """Safe YAML whose values are all JSON values: timestamps stay strings, and an alias is
    refused, since it can make a short file a value too large to judge."""

    def compose_node(self, parent: yaml.Node | None, index: object) -> yaml.Node | None:
        if self.check_event(yaml.AliasEvent):
            mark = self.peek_event().start_mark
            raise ComposerError(None, None, "a record holds no alias", mark)
        return super().compose_node(parent, index)  # pyright: ignore[reportArgumentType]


_Loader.yaml_implicit_resolvers = {
    first: [(tag, regex) for tag, regex in resolvers if tag != "tag:yaml.org,2002:timestamp"]
    for first, resolvers in yaml.SafeLoader.yaml_implicit_resolvers.items()
}


@dataclass(frozen=True)
class Node:
    """One directory of the tree, with every record in it parsed.

    `records` maps a file name to its parsed content, for each `.yaml` and
    `.json` file that parsed; `unreadable` maps the rest of them to the parse
    error. `files` names every regular file, parsed or not. `children` are the
    `q=` and `a=` subdirectories, whatever their parent; other subdirectories
    are not read. `digest` is what a run that saw this node saw of it: the node's files and
    everything beneath it, run records left out (`digest_of`).
    """

    path: Path
    kind: Kind
    records: Mapping[str, Json]
    unreadable: Mapping[str, str]
    files: frozenset[str]
    executable: frozenset[str]
    children: Sequence[Node]
    digest: str = ""


def digest_of(files: Files) -> str:
    """A digest of `files`, their paths, modes and contents, run records left out."""
    seen = hashlib.sha256()
    for name, file in sorted(files.items()):
        if RUN_RECORD.fullmatch(name.rsplit("/", 1)[-1]):
            continue
        for part in (name.encode(), file.mode.encode(), file.data):
            seen.update(len(part).to_bytes(8, "big") + part)
    return seen.hexdigest()


def kind_of(name: str) -> Kind | None:
    if name.startswith("q="):
        return "q"
    elif name.startswith("a="):
        return "a"
    else:
        return None


def parse(name: str, data: bytes) -> Json:
    """Raises ValueError (or a subclass) if the data does not parse."""
    text = data.decode()
    try:
        if name.endswith(".json"):
            return json.loads(text)
        return yaml.load(text, Loader=_Loader)
    except (yaml.YAMLError, RecursionError) as error:
        raise ValueError(str(error)) from error


def load_records(files: Mapping[str, File]) -> tuple[dict[str, Json], dict[str, str]]:
    records: dict[str, Json] = {}
    unreadable: dict[str, str] = {}
    for name, file in files.items():
        if not name.endswith((".yaml", ".json")):
            continue
        try:
            records[name] = parse(name, file.data)
        except ValueError as error:
            unreadable[name] = str(error)
    return records, unreadable


def from_files(path: Path, files: Files, kind: Kind = "root") -> Node:
    """The node of `kind` at `path` whose files, by their path beneath it, are `files`."""
    here: dict[str, File] = {}
    below: dict[str, dict[str, File]] = {}
    for name, file in files.items():
        first, _, rest = name.partition("/")
        if rest:
            below.setdefault(first, {})[rest] = file
        elif file.mode in ("100644", "100755"):
            here[name] = file
    parsed = {n: f for n, f in here.items() if kind != "root" or n in ROOT_RECORDS}
    records, unreadable = load_records(parsed)
    return Node(
        path=path,
        kind=kind,
        records=records,
        unreadable=unreadable,
        files=frozenset(here),
        executable=frozenset(n for n, f in here.items() if f.mode == "100755"),
        children=[from_files(path / d, below[d], k) for d in sorted(below) if (k := kind_of(d))],
        digest=digest_of(files),
    )


def read_file(path: Path) -> File:
    """The file at `path`, never following a symlink, nor reading what is not a regular file;
    one that cannot be read is `other`."""
    try:
        mode = path.lstat().st_mode
        if stat.S_ISLNK(mode):
            return File(os.fsencode(os.readlink(path)), "120000")
        elif stat.S_ISREG(mode):
            return File(path.read_bytes(), "100755" if mode & stat.S_IXUSR else "100644")
    except OSError:
        pass
    return File(b"", "other")


def list_files(directory: Path) -> dict[str, int]:
    """Every file beneath `directory`, by its path from there, and its size, none of it read; a
    symlink is never followed."""
    sizes: dict[str, int] = {}
    for parent, dirs, names in os.walk(directory):
        here = Path(parent)
        prefix = PurePosixPath(here.relative_to(directory))
        names += [d for d in dirs if (here / d).is_symlink()]
        for name in names:
            try:
                sizes[str(prefix / name)] = (here / name).lstat().st_size
            except OSError:
                sizes[str(prefix / name)] = 0
    return sizes


def read_files(directory: Path) -> dict[str, File]:
    """Every file beneath `directory`, by its path from there; a symlink is never followed."""
    return {name: read_file(directory / name) for name in list_files(directory)}


def write_files(directory: Path, files: Files) -> None:
    """Lay `files` out beneath `directory`: an executable as such, a symlink as one."""
    for name, file in files.items():
        path = directory / name
        path.parent.mkdir(parents=True, exist_ok=True)
        if file.mode == "120000":
            path.symlink_to(file.data.decode())
        else:
            _ = path.write_bytes(file.data)
            path.chmod(0o755 if file.mode == "100755" else 0o644)


def load_node(path: Path, kind: Kind) -> Node:
    """The node at `path` and everything beneath it, as it is on disk."""
    return from_files(path, read_files(path), kind)


def load(root: Path) -> Node:
    """The whole tree beneath `root` as it is on disk, which is itself the node of kind `root`."""
    return load_node(root, "root")


def committed_files(root: Path) -> Files:
    """The files beneath `root` as committed at `HEAD`."""
    blobs = git.committed_files(root)
    return {name: File(data, mode) for name, (mode, data) in blobs.items()}


def committed(root: Path) -> Node:
    """The tree beneath `root` as committed at `HEAD`: the record."""
    return from_files(root, committed_files(root))


def find(node: Node, path: Path) -> Node | None:
    """The node at `path` at or beneath `node`, if there is one."""
    if node.path == path:
        return node
    for child in node.children:
        if path.is_relative_to(child.path):
            return find(child, path)
    return None


def walk(node: Node) -> Iterator[Node]:
    """Every node beneath `node`, parents before children, in path order; not `node` itself."""
    for child in node.children:
        yield child
        yield from walk(child)
