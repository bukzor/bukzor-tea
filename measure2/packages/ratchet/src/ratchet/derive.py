"""What the records imply: states, next actions, spend. Pure: values in, values out.

Nothing derived here is ever stored. Every function is total over any tree,
valid or not, so that `status` and `next` still answer while `lint` fails.
"""

from __future__ import annotations

from collections.abc import Iterator, Mapping, Sequence
from typing import Literal, TypedDict

from .tree import Json, Node, walk

type AnswerState = Literal["broken", "holds", "fails", "worked", "decomposed", "proposed"]
type QuestionState = Literal["answered", "open"]
type Action = Literal["accept", "compose", "work", "propose"]
type Role = Literal["propose", "work", "accept"]

ROLES: Sequence[Role] = ("propose", "work", "accept")
# Nearest to done first, so that work in flight finishes before more starts.
ACTIONS: Sequence[Action] = ("accept", "compose", "work", "propose")
ROLE: Mapping[Action, Role] = {
    "accept": "accept",
    "compose": "work",
    "work": "work",
    "propose": "propose",
}
LIVE: frozenset[AnswerState] = frozenset({"proposed", "decomposed", "worked"})
DEFAULT_BUDGET_MINUTES = 30


class Spend(TypedDict):
    limit: int | None
    spent: int
    remaining: int | None


def field(node: Node, record: str, key: str) -> Json:
    """`record`'s value at `key`, or None if the record is absent or not a mapping."""
    content = node.records.get(record)
    if isinstance(content, Mapping):
        return content.get(key)
    else:
        return None


def answers(question: Node) -> Sequence[Node]:
    return [child for child in question.children if child.kind == "a"]


def questions(node: Node) -> Sequence[Node]:
    return [child for child in node.children if child.kind == "q"]


def answer_state(answer: Node) -> AnswerState:
    """The first state of the plan's table that matches."""
    verdict = field(answer, "verdict.yaml", "verdict")
    finding = field(answer, "finding.yaml", "finding")
    if verdict == "broken":
        return "broken"
    elif verdict == "accepted" and finding == "supported":
        return "holds"
    elif verdict == "accepted" and finding == "refuted":
        return "fails"
    elif "finding.yaml" in answer.files and "verdict.yaml" not in answer.files:
        return "worked"
    elif "finding.yaml" not in answer.files and questions(answer):
        return "decomposed"
    else:
        return "proposed"


def question_state(question: Node) -> QuestionState:
    holds = any(answer_state(a) == "holds" for a in answers(question))
    return "answered" if holds else "open"


def state(node: Node) -> AnswerState | QuestionState:
    match node.kind:
        case "q":
            return question_state(node)
        case "a":
            return answer_state(node)
        case "root":
            raise AssertionError(node.path)


def ready(node: Node) -> Iterator[tuple[Action, Node]]:
    """Every action ready at or beneath `node`, in tree order."""
    if node.kind == "q":
        if question_state(node) == "answered":
            return
        if not any(answer_state(a) in LIVE for a in answers(node)):
            yield "propose", node
    elif node.kind == "a":
        match answer_state(node):
            case "worked":
                yield "accept", node
            case "decomposed":
                if all(question_state(q) == "answered" for q in questions(node)):
                    yield "compose", node
            case "proposed":
                yield "work", node
            case "holds" | "fails" | "broken":
                return
    for child in node.children:
        yield from ready(child)


def next_actions(root: Node) -> Sequence[tuple[Action, Node]]:
    """Every action ready now, accept first and propose last; tree order within each."""
    return sorted(ready(root), key=lambda pair: ACTIONS.index(pair[0]))


def run_records(root: Node) -> Iterator[tuple[Node, str]]:
    """(node, file name) for every `run.*.yaml` in the tree."""
    for node in walk(root):
        for name in sorted(node.records):
            if name.startswith("run."):
                yield node, name


def tokens(record: Json) -> int:
    value = record.get("tokens") if isinstance(record, Mapping) else None
    return value if isinstance(value, int) else 0


def spend(root: Node) -> Spend:
    """The limit in force (the last row of `spend-limit.yaml`), and the tokens all runs spent."""
    spent = sum(tokens(node.records[name]) for node, name in run_records(root))
    rows = root.records.get("spend-limit.yaml")
    last = rows[-1] if isinstance(rows, list) and rows else None
    limit = tokens(last) if isinstance(last, Mapping) else None
    remaining = None if limit is None else limit - spent
    return {"limit": limit, "spent": spent, "remaining": remaining}


def budget_minutes(question: Node) -> float:
    value = field(question, "question.yaml", "budget-minutes")
    return value if isinstance(value, (int, float)) else DEFAULT_BUDGET_MINUTES
