"""The rules a record tree obeys. Each problem names the rule it breaks.

Rules:
  record            every file in a `q=` directory is a known record for it, and
                    every named record in a `q=`/`a=` directory parses and
                    validates against its schema; an `a=` directory also holds
                    any other regular file (the code its `check` runs and the
                    code that produced its `result.json`), but not a run
                    record of the wrong role; each directory has its own
                    record; and `spend-limit.yaml` at the root validates
  shape             `q=` and `a=` alternate, roots are `q=`, and no other
                    directories exist
  finding-evidence  `finding.yaml` requires an executable `check` and a
                    `result.json`
  underdefined      an answer to a question with `result-form: null` has a
                    finding only if it has `q=` children
  verdict-runs      `verdict.yaml` requires a `finding.yaml`, a work run and an
                    accept run, and no agent appears in both roles
  givens            a `{path, commit}` given resolves in git; an `{answer}`
                    given names an answer in the tree that holds
"""

from __future__ import annotations

import re
from collections.abc import Callable, Iterator, Mapping, Sequence
from functools import cache
from pathlib import Path
from typing import Literal, TypedDict

import jsonschema
import yaml
from referencing import Registry, Resource
from referencing.jsonschema import Schema, SchemaRegistry

from . import git
from .derive import Role, answer_state, field, questions
from .tree import Kind, Node, walk

type Rule = Literal["record", "shape", "finding-evidence", "underdefined", "verdict-runs", "givens"]

SCHEMAS = Path(__file__).parent / "schema"
RUN = re.compile(r"run\.(?P<role>[a-z]+)\.[1-9][0-9]*\.yaml")
OWN: Mapping[Kind, str] = {"q": "question.yaml", "a": "answer.yaml"}
# The files each kind of directory may hold besides run records. At the root,
# files not named here (the tripwire register, a CLAUDE.md) are not ratchet's.
RECORDS: Mapping[Kind, frozenset[str]] = {
    "root": frozenset({"spend-limit.yaml"}),
    "q": frozenset({"question.yaml", "need.yaml", "notes.yaml"}),
    "a": frozenset(
        {"answer.yaml", "finding.yaml", "verdict.yaml", "notes.yaml", "check", "result.json"}
    ),
}
RUN_ROLES: Mapping[Kind, frozenset[Role]] = {
    "root": frozenset(),
    "q": frozenset({"propose"}),
    "a": frozenset({"work", "accept"}),
}
UNSCHEMED = frozenset({"check", "result.json"})


class Problem(TypedDict):
    path: Path
    rule: Rule
    error: str


@cache
def registry() -> SchemaRegistry:
    resources = [
        (path.name, Resource[Schema].from_contents(yaml.safe_load(path.read_text())))
        for path in SCHEMAS.glob("*.jsonschema.yaml")
    ]
    return Registry[Schema]().with_resources(resources)


@cache
def validator(schema: str) -> jsonschema.Draft202012Validator:
    contents = registry().contents(f"{schema}.jsonschema.yaml")
    assert isinstance(contents, Mapping), schema
    return jsonschema.Draft202012Validator(contents, registry=registry())


def run_role(name: str) -> str | None:
    """The role in a run record's file name, or None if `name` is not one."""
    match = RUN.fullmatch(name)
    return match["role"] if match else None


def schema_of(kind: Kind, name: str) -> str | None:
    """The schema a file of this name in this kind of directory obeys, or None if unknown."""
    role = run_role(name)
    if role is not None:
        return "run" if role in RUN_ROLES[kind] else None
    elif name in RECORDS[kind]:
        return name.split(".")[0]
    else:
        return None


def record_problems(node: Node) -> Iterator[tuple[Path, str]]:
    for name in sorted(node.files):
        schema = schema_of(node.kind, name)
        if node.kind == "root" and schema is None:
            continue
        elif schema is None and node.kind == "a" and run_role(name) is None:
            continue  # the code beside the check, not a record
        elif schema is None:
            yield node.path / name, f"not a record a {node.kind}= directory holds"
        elif name in node.unreadable:
            yield node.path / name, f"does not parse: {node.unreadable[name]}"
        elif name not in UNSCHEMED and name in node.records:
            for error in validator(schema).iter_errors(node.records[name]):
                yield node.path / name, f"{error.json_path}: {error.message}"
            role = run_role(name)
            if role is not None and field(node, name, "role") != role:
                yield node.path / name, f"its role is not {role!r}, as its name says"
    own = OWN.get(node.kind)
    if own is not None and own not in node.files:
        yield node.path, f"has no {own}"


def shape_problems(node: Node) -> Iterator[tuple[Path, str]]:
    expected = {"root": "q", "q": "a", "a": "q"}[node.kind]
    for child in node.children:
        if child.kind != expected:
            yield child.path, f"a {child.kind}= directory inside a {node.kind} directory"
    for stray in node.strays:
        yield node.path / stray, "a directory that is neither q= nor a="


def finding_problems(node: Node) -> Iterator[tuple[Path, str]]:
    if node.kind != "a" or "finding.yaml" not in node.files:
        return
    if "check" not in node.executable:
        yield node.path / "check", "a finding needs an executable check"
    if "result.json" not in node.files:
        yield node.path / "result.json", "a finding needs a result.json"


def underdefined_problems(node: Node, parent: Node) -> Iterator[tuple[Path, str]]:
    if node.kind != "a" or parent.kind != "q" or "finding.yaml" not in node.files:
        return
    question = parent.records.get("question.yaml")
    stated = isinstance(question, Mapping) and "result-form" in question
    if stated and field(parent, "question.yaml", "result-form") is None and not questions(node):
        yield node.path, "answers an underdefined question but has no sub-questions"


def agents(node: Node, role: str) -> set[str]:
    """The agent of each run of `role` here; a run whose agent is unreadable still counts."""
    return {str(field(node, name, "agent")) for name in node.files if run_role(name) == role}


def verdict_problems(node: Node) -> Iterator[tuple[Path, str]]:
    if node.kind != "a" or "verdict.yaml" not in node.files:
        return
    if "finding.yaml" not in node.files:
        yield node.path, "a verdict needs a finding"
    work, accept = agents(node, "work"), agents(node, "accept")
    if not work:
        yield node.path, "a verdict needs a work run"
    if not accept:
        yield node.path, "a verdict needs an accept run"
    for agent in sorted(work & accept):
        yield node.path, f"agent {agent!r} both worked and accepted"


def givens(node: Node) -> Sequence[Mapping[str, object]]:
    own = OWN.get(node.kind)
    value = field(node, own, "givens") if own else None
    items: Sequence[object] = value if isinstance(value, list) else []
    return [item for item in items if isinstance(item, Mapping)]


def given_problems(
    node: Node, repo: Path | None, answers: Mapping[Path, Node]
) -> Iterator[tuple[Path, str]]:
    for given in givens(node):
        path, commit, answer = given.get("path"), given.get("commit"), given.get("answer")
        if isinstance(path, str) and isinstance(commit, str):
            if repo is None or not git.object_exists(repo, commit, path):
                yield node.path, f"given {commit}:{path} is not in the repository"
        elif isinstance(answer, str):
            found = answers.get(repo / answer) if repo else None
            if found is None or answer_state(found) != "holds":
                yield node.path, f"given answer {answer} is not an answer that holds"


def node_problems(
    node: Node, parent: Node | None, repo: Path | None, answers: Mapping[Path, Node]
) -> Iterator[tuple[Rule, Path, str]]:
    checks: Sequence[tuple[Rule, Callable[[], Iterator[tuple[Path, str]]]]] = [
        ("record", lambda: record_problems(node)),
        ("shape", lambda: shape_problems(node)),
        ("finding-evidence", lambda: finding_problems(node)),
        ("underdefined", lambda: underdefined_problems(node, parent) if parent else iter(())),
        ("verdict-runs", lambda: verdict_problems(node)),
        ("givens", lambda: given_problems(node, repo, answers)),
    ]
    for rule, check in checks:
        for path, error in check():
            yield rule, path, error
    for child in node.children:
        yield from node_problems(child, node, repo, answers)


def lint(root: Node, repo: Path | None) -> Sequence[Problem]:
    """Every problem in the tree. `repo` is the git work tree that givens resolve in."""
    answers = {node.path: node for node in walk(root) if node.kind == "a"}
    return [
        {"path": path, "rule": rule, "error": error}
        for rule, path, error in node_problems(root, None, repo, answers)
    ]
