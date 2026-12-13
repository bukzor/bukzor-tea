"""Read a record tree from disk into plain values; nothing else here touches the filesystem.

The tree is what git would keep: an untracked path git ignores (a
`__pycache__/` a check left) is not in it. The tree's root holds `q=<slug>/` directories and `spend-limit.yaml`. A `q=`
directory holds a question's records and its `a=` directories; an `a=`
directory holds an answer's records and its `q=` directories.
"""

from __future__ import annotations

import json
import os
from collections.abc import Iterator, Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Literal

import yaml

from . import git

type Kind = Literal["root", "q", "a"]
type Json = str | int | float | bool | None | Sequence[Json] | Mapping[str, Json]

ROOT_RECORDS = frozenset({"spend-limit.yaml"})


class _Loader(yaml.SafeLoader):
    """Safe YAML whose values are all JSON values: timestamps stay strings."""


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
    `q=` and `a=` subdirectories, whatever their parent; `strays` names every
    other subdirectory.
    """

    path: Path
    kind: Kind
    records: Mapping[str, Json]
    unreadable: Mapping[str, str]
    files: frozenset[str]
    executable: frozenset[str]
    children: Sequence[Node]
    strays: Sequence[str]


def kind_of(name: str) -> Kind | None:
    if name.startswith("q="):
        return "q"
    elif name.startswith("a="):
        return "a"
    else:
        return None


def parse(name: str, text: str) -> Json:
    """Raises ValueError (or a subclass) if the text does not parse."""
    if name.endswith(".json"):
        return json.loads(text)
    else:
        try:
            return yaml.load(text, Loader=_Loader)
        except yaml.YAMLError as error:
            raise ValueError(str(error)) from error


def load_records(path: Path, names: Sequence[str]) -> tuple[dict[str, Json], dict[str, str]]:
    records: dict[str, Json] = {}
    unreadable: dict[str, str] = {}
    for name in names:
        if not name.endswith((".yaml", ".json")):
            continue
        text = (path / name).read_text()
        try:
            records[name] = parse(name, text)
        except ValueError as error:
            unreadable[name] = str(error)
    return records, unreadable


def load_node(path: Path, kind: Kind, ignored: frozenset[Path] = frozenset()) -> Node:
    """The node at `path` and everything beneath it, but no path in `ignored`."""
    entries = sorted(e for e in path.iterdir() if e not in ignored)
    files = [e.name for e in entries if e.is_file()]
    dirs = [e for e in entries if e.is_dir()]
    parsed = [f for f in files if f in ROOT_RECORDS] if kind == "root" else files
    records, unreadable = load_records(path, parsed)
    return Node(
        path=path,
        kind=kind,
        records=records,
        unreadable=unreadable,
        files=frozenset(files),
        executable=frozenset(f for f in files if os.access(path / f, os.X_OK)),
        children=[load_node(d, k, ignored) for d in dirs if (k := kind_of(d.name))],
        strays=[d.name for d in dirs if not kind_of(d.name)],
    )


def load(root: Path) -> Node:
    """The whole tree beneath `root`, which is itself the node of kind `root`."""
    return load_node(root, "root", git.ignored(root))


def walk(node: Node) -> Iterator[Node]:
    """Every node beneath `node`, parents before children, in path order; not `node` itself."""
    for child in node.children:
        yield child
        yield from walk(child)
