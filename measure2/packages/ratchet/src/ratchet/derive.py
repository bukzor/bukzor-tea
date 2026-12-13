"""What the records imply: states, next actions, spend. Pure: values in, values out.

Nothing derived here is ever stored. Every function is total over any tree,
valid or not, so that `status` and `next` still answer while `lint` fails.
"""

from __future__ import annotations

from collections.abc import Iterator, Mapping, Sequence
from typing import Literal, TypedDict

from .schemas import validator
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


type Unit = Literal["tokens", "dollars"]
UNITS: Sequence[Unit] = ("tokens", "dollars")


class Spend(TypedDict):
    """The limit in force, in its `unit`, against both sums over every run record.

    `spent` and `remaining` are in `unit`; `uncosted` counts the records with
    no `billed.dollars`, which count as zero dollars.
    """

    unit: Unit | None
    limit: float | None
    spent: float
    remaining: float | None
    tokens: int
    dollars: float
    uncosted: int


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


def valid(node: Node, record: str) -> bool:
    """Whether `record` is in `node`, parses, and obeys its schema (`record` minus `.yaml`)."""
    if record not in node.records:
        return False
    schema = validator(record.removesuffix(".yaml"))
    return schema.is_valid(node.records[record])  # pyright: ignore[reportUnknownMemberType]


def answer_state(answer: Node) -> AnswerState:
    """The first state of the plan's table that matches.

    A finding or verdict that does not parse or obey its schema counts as absent.
    """
    has_finding, has_verdict = valid(answer, "finding.yaml"), valid(answer, "verdict.yaml")
    verdict = field(answer, "verdict.yaml", "verdict") if has_verdict else None
    finding = field(answer, "finding.yaml", "finding") if has_finding else None
    if verdict == "broken":
        return "broken"
    elif verdict == "accepted" and finding == "supported":
        return "holds"
    elif verdict == "accepted" and finding == "refuted":
        return "fails"
    elif has_finding and not has_verdict:
        return "worked"
    elif not has_finding and questions(answer):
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


def dollars(record: Json) -> float | None:
    """A run record's `billed.dollars`, or None if it has none."""
    billed = record.get("billed") if isinstance(record, Mapping) else None
    value = billed.get("dollars") if isinstance(billed, Mapping) else None
    return value if isinstance(value, (int, float)) else None


def limit_in_force(rows: Json) -> tuple[Unit, float] | None:
    """The unit and amount of the last row of `spend-limit.yaml`, if it names one."""
    last = rows[-1] if isinstance(rows, list) and rows else None
    if not isinstance(last, Mapping):
        return None
    for unit in UNITS:
        value = last.get(unit)
        if isinstance(value, (int, float)):
            return unit, value
    return None


def spend(root: Node) -> Spend:
    """The limit in force (the last row of `spend-limit.yaml`), and what all runs spent."""
    records = [node.records[name] for node, name in run_records(root)]
    costs = [dollars(record) for record in records]
    spent_tokens = sum(tokens(record) for record in records)
    spent_dollars = round(sum(cost for cost in costs if cost is not None), 6)
    force = limit_in_force(root.records.get("spend-limit.yaml"))
    unit, limit = force if force else (None, None)
    spent = spent_dollars if unit == "dollars" else spent_tokens
    return {
        "unit": unit,
        "limit": limit,
        "spent": spent,
        "remaining": None if limit is None else limit - spent,
        "tokens": spent_tokens,
        "dollars": spent_dollars,
        "uncosted": costs.count(None),
    }


def budget_minutes(question: Node) -> float:
    value = field(question, "question.yaml", "budget-minutes")
    return value if isinstance(value, (int, float)) else DEFAULT_BUDGET_MINUTES
