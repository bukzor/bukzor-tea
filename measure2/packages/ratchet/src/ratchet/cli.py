"""ratchet [--root DIR] SUBCOMMAND: read a tree of questions and answers; JSON lines on stdout.

Every path printed is `DIR` joined with the path beneath it, so it is usable
from where ratchet was run. Only `record-run` and `drive` write anything.
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
import sys
from collections.abc import Callable, Iterable, Mapping, Sequence
from pathlib import Path

from . import derive, drive, git, lint, tree
from .tree import Json

type Show = Callable[[Path], str]


def parse_args(argv: Sequence[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(prog="ratchet", description=__doc__)
    _ = parser.add_argument("--root", default="questions", help="the tree (default: questions)")
    commands = parser.add_subparsers(dest="command", required=True)
    for name, summary in [
        ("lint", "one line per problem; exit 1 if any"),
        ("status", "one line per question and answer: path, state"),
        ("next", "one line per ready action: action, role, path; accept first, propose last"),
        ("checks", "rerun every check; exit 1 if one disagrees with a holding or failing answer"),
        ("runs", "one line per run record"),
        (
            "spend",
            "the limit in force, in its unit, and both sums; exit 1 if none remains or no limit",
        ),
        ("edits-after-acceptance", "records changed in git after their verdict; exit 1 if any"),
    ]:
        _ = commands.add_parser(name, help=summary)
    record = commands.add_parser("record-run", help="write the next run record in DIR")
    _ = record.add_argument("dir", type=Path, metavar="DIR", help="the q= or a= directory run on")
    _ = record.add_argument("--role", required=True, choices=derive.ROLES)
    _ = record.add_argument("--agent", required=True, help="the run's agent or session id")
    _ = record.add_argument("--started", required=True, help="ISO 8601 timestamp")
    _ = record.add_argument("--minutes", required=True, type=float)
    _ = record.add_argument("--tokens", required=True, type=int)
    drive_ = commands.add_parser(
        "drive",
        help="one turn: launch the first ready action and record it",
        description=drive.__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    _ = drive_.add_argument(
        "--since",
        type=lambda text: datetime.datetime.fromisoformat(text).astimezone(),
        help="ISO 8601 time the allowance's pace is measured from: the `since` of the first turn",
    )
    return parser.parse_args(argv)


def emit(rows: Iterable[Mapping[str, object]]) -> None:
    for row in rows:
        print(json.dumps(row))


def now() -> str:
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


def record_run(args: argparse.Namespace) -> int:
    directory: Path = args.dir
    kind = tree.kind_of(directory.resolve().name)
    if kind is None or args.role not in lint.RUN_ROLES[kind]:
        print(f"ratchet: {directory}: a {args.role} run is not recorded here", file=sys.stderr)
        return 1
    question = directory if kind == "q" else directory.parent
    record: Mapping[str, Json] = {
        "role": args.role,
        "agent": args.agent,
        "started": args.started,
        "ended": now(),
        "minutes": args.minutes,
        "tokens": args.tokens,
        "budget-minutes": derive.budget_minutes(tree.load_node(question, "q")),
    }
    errors = list(lint.validator("run").iter_errors(record))
    for error in errors:
        print(f"ratchet: {error.json_path}: {error.message}", file=sys.stderr)
    if errors:
        return 1
    emit([{"path": str(drive.write_run_record(directory, record))}])
    return 0


def run_checks(root: tree.Node, shown: Show) -> int:
    disagree = False
    for node in tree.walk(root):
        if node.kind != "a" or "check" not in node.files:
            continue
        state = derive.answer_state(node)
        ran = git.run_check(node.path)
        disagree |= state in ("holds", "fails") and ran["exit"] != 0
        emit([{"path": shown(node.path), "state": state, **ran}])
    return 1 if disagree else 0


def report_edits_after_acceptance(root: tree.Node, repo: Path | None, shown: Show) -> int:
    assert repo is not None, ("not in a git work tree", root.path)
    found = False
    for node in tree.walk(root):
        verdict = node.path / "verdict.yaml"
        accepted = git.first_added(repo, verdict) if "verdict.yaml" in node.files else None
        if accepted is None:
            continue
        frozen = [node.path, node.path.parent / "question.yaml"]
        for commit, path in git.changed_since(repo, accepted, frozen):
            found = True
            emit([{"path": shown(path), "answer": shown(node.path), "commit": commit}])
    return 1 if found else 0


def main(argv: Sequence[str] = sys.argv[1:]) -> int:
    args = parse_args(argv)
    if args.command == "record-run":
        return record_run(args)
    if args.command == "drive":
        rows, status = drive.turn(args.root, args.since)
        emit(rows)
        return status
    root = tree.load(Path(args.root).resolve())

    def shown(path: Path) -> str:
        return os.path.normpath(os.path.join(args.root, path.relative_to(root.path)))

    repo = git.toplevel(root.path)
    match args.command:
        case "lint":
            problems = lint.lint(root, repo)
            emit({**p, "path": shown(p["path"])} for p in problems)
            return 1 if problems else 0
        case "status":
            emit({"path": shown(n.path), "state": derive.state(n)} for n in tree.walk(root))
            return 0
        case "next":
            emit(
                {"action": action, "role": derive.ROLE[action], "path": shown(node.path)}
                for action, node in derive.next_actions(root)
            )
            return 0
        case "checks":
            return run_checks(root, shown)
        case "runs":
            emit(run_row(node, name, shown) for node, name in derive.run_records(root))
            return 0
        case "spend":
            spend = derive.spend(root)
            emit([spend])
            exhausted = spend["remaining"] is None or spend["remaining"] <= 0
            return 1 if exhausted else 0
        case "edits-after-acceptance":
            return report_edits_after_acceptance(root, repo, shown)
        case other:
            raise AssertionError(other)


def run_row(node: tree.Node, name: str, shown: Show) -> Mapping[str, object]:
    record = node.records[name]
    fields: Mapping[str, object] = record if isinstance(record, Mapping) else {}
    return {"path": shown(node.path / name), **fields}


if __name__ == "__main__":
    sys.exit(main())
