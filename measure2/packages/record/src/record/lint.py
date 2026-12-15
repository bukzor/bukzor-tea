"""The rules a record tree obeys. Each problem names the rule it breaks.

The tree is what it is given: the record (`tree.committed`), or what the
driver would make of it by carrying a run's additions.

Rules:
  record            every named record in a `q=`/`a=` directory parses and
                    validates against its schema, and no run record is of a
                    role its directory does not hold; each directory has its
                    own record; and `spend-limit.yaml` at the root validates.
                    Any other file or directory is not ratchet's (the code an
                    answer's `check` runs, a draft)
  shape             `q=` and `a=` alternate, and roots are `q=`
  finding-evidence  `finding.yaml` requires an executable `check` and a
                    `result.json`
  underdefined      an answer with a finding and sub-questions has each of
                    them answered
  verdict-runs      `verdict.yaml` requires a `finding.yaml`, a work run and an
                    accept run, and no agent appears in both roles
  givens            a `{path, commit}` given resolves in git; an `{answer}`
                    given names an answer in the tree that holds; a
                    `{ruling}` given stands only in a root question, which
                    no run adds (`WRITE_SETS`), so no run can say who ruled
"""

from __future__ import annotations

import re
from collections.abc import Callable, Iterator, Mapping, Sequence
from pathlib import Path
from typing import Literal, TypedDict

from . import git
from .derive import Action, Role, answer_state, field, question_state, questions
from .schemas import validator
from .tree import Kind, Node, walk

type Rule = Literal["record", "shape", "finding-evidence", "underdefined", "verdict-runs", "givens"]

RUN = re.compile(r"run\.(?P<role>[a-z]+)\.[1-9][0-9]*\.yaml")
OWN: Mapping[Kind, str] = {"q": "question.yaml", "a": "answer.yaml"}
# The records each kind of directory holds besides run records. A file not
# named here (the tripwire register, a CLAUDE.md) is not ratchet's.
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

# WRITE_SETS: what a run may add inside its own directory, by the action it was
# launched for, and by the part of its ending each addition belongs to. A pattern
# is a path from the run's directory: `a=*` or `q=*` matches a directory no commit
# holds yet, and `OTHER` a file outside any `q=` or `a=` directory whose name is
# not a record's (the code a check runs). Whatever matches none is not carried.
# No action adds a name beginning with `.`, a run record, `need.yaml`, or
# instructions that a later run started at or below them would load
# (`NEVER_ADDED`). A work run's ending is one of `ENDINGS`, each marked by the
# file named there; one that leaves both has neither carried. Each action's role
# definition names its endings, and a test holds the two to agree.
type Part = Literal["answers", "finding", "sub-questions", "verdict", "notes"]
OTHER = "**"
FINDING = ("finding.yaml", "result.json", "check", OTHER)
WRITE_SETS: Mapping[Action, Mapping[Part, Sequence[str]]] = {
    "propose": {"answers": ("a=*/answer.yaml", "a=*/notes.yaml"), "notes": ("notes.yaml",)},
    "work": {
        "finding": FINDING,
        "sub-questions": ("q=*/question.yaml",),
        "notes": ("notes.yaml",),
    },
    "decompose": {"sub-questions": ("q=*/question.yaml",), "notes": ("notes.yaml",)},
    "compose": {"finding": FINDING, "notes": ("notes.yaml",)},
    "accept": {"verdict": ("verdict.yaml",), "notes": ("notes.yaml",)},
}
ENDINGS: Mapping[Part, str] = {"finding": "finding.yaml", "sub-questions": "q=*/question.yaml"}
NEVER_ADDED = frozenset({"need.yaml", "CLAUDE.md", "CLAUDE.local.md"})


class Problem(TypedDict):
    path: Path
    rule: Rule
    error: str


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
        elif schema is None and run_role(name) is None:
            continue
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


def finding_problems(node: Node) -> Iterator[tuple[Path, str]]:
    if node.kind != "a" or "finding.yaml" not in node.files:
        return
    if "check" not in node.executable:
        yield node.path / "check", "a finding needs an executable check"
    if "result.json" not in node.files:
        yield node.path / "result.json", "a finding needs a result.json"


def underdefined_problems(node: Node) -> Iterator[tuple[Path, str]]:
    """A finding composed from sub-questions waits for each of them to be answered.

    That a question with `result-form: null` is answered only through
    sub-questions is kept by what the driver carries (`WRITE_SETS`), not here.
    """
    if node.kind != "a" or "finding.yaml" not in node.files:
        return
    for question in questions(node):
        if question_state(question) != "answered":
            yield node.path, f"has a finding while its sub-question {question.path.name} is open"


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
    node: Node, repo: Path | None, answers: Mapping[Path, Node], root: Path
) -> Iterator[tuple[Path, str]]:
    for given in givens(node):
        path, commit, answer = given.get("path"), given.get("commit"), given.get("answer")
        if "ruling" in given and not (node.kind == "q" and node.path.parent == root):
            yield node.path, "a ruling is given only by a root question; cite that by path and commit"
        elif isinstance(path, str) and isinstance(commit, str):
            if repo is None or not git.object_exists(repo, commit, path):
                yield node.path, f"given {commit}:{path} is not in the repository"
        elif isinstance(answer, str):
            found = answers.get(repo / answer) if repo else None
            if found is None or answer_state(found) != "holds":
                yield node.path, f"given answer {answer} is not an answer that holds"


def node_problems(
    node: Node, repo: Path | None, answers: Mapping[Path, Node], root: Path
) -> Iterator[tuple[Rule, Path, str]]:
    checks: Sequence[tuple[Rule, Callable[[], Iterator[tuple[Path, str]]]]] = [
        ("record", lambda: record_problems(node)),
        ("shape", lambda: shape_problems(node)),
        ("finding-evidence", lambda: finding_problems(node)),
        ("underdefined", lambda: underdefined_problems(node)),
        ("verdict-runs", lambda: verdict_problems(node)),
        ("givens", lambda: given_problems(node, repo, answers, root)),
    ]
    for rule, check in checks:
        for path, error in check():
            yield rule, path, error
    for child in node.children:
        yield from node_problems(child, repo, answers, root)


def lint(root: Node, repo: Path | None) -> Sequence[Problem]:
    """Every problem in the tree. `repo` is the git work tree that givens resolve in."""
    answers = {node.path: node for node in walk(root) if node.kind == "a"}
    return [
        {"path": path, "rule": rule, "error": error}
        for rule, path, error in node_problems(root, repo, answers, root.path)
    ]
