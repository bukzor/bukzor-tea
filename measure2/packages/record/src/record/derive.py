"""What the records imply: states, next actions, spend. Pure: values in, values out.

Nothing derived here is ever stored. Every function is total over any tree,
valid or not, so that `status` and `next` still answer while `lint` fails.
"""

from __future__ import annotations

import math
from collections.abc import Iterable, Iterator, Mapping, Sequence
from typing import Literal, TypedDict

from . import tree
from .schemas import validator
from .tree import Json, Node, walk

type AnswerState = Literal["broken", "holds", "fails", "worked", "decomposed", "proposed"]
type QuestionState = Literal["answered", "open"]
type Action = Literal["accept", "compose", "work", "decompose", "propose"]
type Role = Literal["propose", "work", "accept"]

ROLES: Sequence[Role] = ("propose", "work", "accept")
# Each action is launched with its own role definition, `.claude/agents/task-ACTION.md`, and
# its run is recorded under the role that does it. `work` and `decompose` are both the work on a
# proposed answer: `decompose` where the question's `result-form` is null, so that sub-questions
# are its only ending (`carry.judge.WRITE_SETS`).
ROLE: Mapping[Action, Role] = {
    "accept": "accept",
    "compose": "work",
    "work": "work",
    "decompose": "work",
    "propose": "propose",
}
# Nearest to done first, so that work in flight finishes before more starts.
STAGE: Mapping[Action, int] = {"accept": 0, "compose": 1, "work": 2, "decompose": 2, "propose": 3}
LIVE: frozenset[AnswerState] = frozenset({"proposed", "decomposed", "worked"})
DEFAULT_BUDGET_MINUTES = 30


type Unit = Literal["tokens", "dollars"]
UNITS: Sequence[Unit] = ("tokens", "dollars")


class Spend(TypedDict):
    """The limit in force, in its `unit`, against both sums over every run record.

    `spent` and `remaining` are in `unit`; `uncosted` counts the records with
    no `billed.dollars` (which count as zero dollars) and those marked
    `uncosted`, which the limit already charges their told budget.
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


def underdefined(question: Node) -> bool:
    """Whether `question` states that it has no result form (`result-form: null`)."""
    record = question.records.get("question.yaml")
    return isinstance(record, Mapping) and "result-form" in record and record["result-form"] is None


def ready(node: Node, question: Node | None = None) -> Iterator[tuple[Action, Node]]:
    """Every action ready at or beneath `node`, in tree order; `question` is an answer's own."""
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
                yield "decompose" if question and underdefined(question) else "work", node
            case "holds" | "fails" | "broken":
                return
    for child in node.children:
        yield from ready(child, node if node.kind == "q" else None)


def stalled(role: Role, node: Node) -> bool:
    """Whether the last two runs of `role` on `node` saw it as it is now.

    A run record's `saw` is the digest of its node as committed, run records aside
    (`Node.digest`). Both runs saw what is there now, so neither added anything to it; any
    addition since (the owner's note, a new answer) releases the action. A run with no `saw`
    never counts.
    """
    runs: list[tuple[int, Json]] = []
    for name in node.records:
        match = tree.RUN_RECORD.fullmatch(name)
        if match and match["role"] == role:
            runs.append((int(name.split(".")[2]), node.records[name]))
    last = [record for _, record in sorted(runs, key=lambda run: run[0])[-2:]]
    return len(last) == 2 and all(
        isinstance(record, Mapping) and record.get("saw") == node.digest for record in last
    )


def in_order(actions: Iterable[tuple[Action, Node]]) -> Sequence[tuple[Action, Node]]:
    return sorted(actions, key=lambda pair: STAGE[pair[0]])


def next_actions(root: Node) -> Sequence[tuple[Action, Node]]:
    """Every action ready now and not stalled, accept first and propose last; tree order
    within each."""
    return in_order(pair for pair in ready(root) if not stalled(ROLE[pair[0]], pair[1]))


def stalled_actions(root: Node) -> Sequence[tuple[Action, Node]]:
    """Every action ready now that is stalled (`stalled`), in the order of `next_actions`."""
    return in_order(pair for pair in ready(root) if stalled(ROLE[pair[0]], pair[1]))


def run_records(root: Node) -> Iterator[tuple[Node, str]]:
    """(node, file name) for every run record (`tree.RUN_RECORD`) in the tree."""
    for node in walk(root):
        for name in sorted(node.records):
            if tree.RUN_RECORD.fullmatch(name):
                yield node, name


def amount(value: Json) -> float | None:
    """`value` if it is a number that can be spent: finite and not below zero."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    return value if math.isfinite(value) and value >= 0 else None


def tokens(record: Json) -> int:
    value = record.get("tokens") if isinstance(record, Mapping) else None
    return value if isinstance(value, int) and amount(value) is not None else 0


def dollars(record: Json) -> float | None:
    """A run record's `billed.dollars`, or None if it has none it could have spent."""
    billed = record.get("billed") if isinstance(record, Mapping) else None
    return amount(billed.get("dollars")) if isinstance(billed, Mapping) else None


def limit_in_force(rows: Json) -> tuple[Unit, float] | None:
    """The unit and amount of the last row of `spend-limit.yaml`, if it names one."""
    last = rows[-1] if isinstance(rows, list) and rows else None
    if not isinstance(last, Mapping):
        return None
    for unit in UNITS:
        value = amount(last.get(unit))
        if value is not None:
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
        "uncosted": sum(
            cost is None or record.get("uncosted") is True
            for cost, record in zip(costs, records)
            if isinstance(record, Mapping)
        ),
    }


def budget_minutes(question: Node) -> float:
    """The question's `budget-minutes`, or the default if it has none a run could be held to."""
    value = amount(field(question, "question.yaml", "budget-minutes"))
    return value if value else DEFAULT_BUDGET_MINUTES
