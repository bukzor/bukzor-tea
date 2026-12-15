"""ratchet [--root DIR] SUBCOMMAND: read a tree of questions and answers; JSON lines on stdout.

The tree read is the record: `DIR` as committed at `HEAD`, never the working
tree. Every path printed is `DIR` joined with the path beneath it, so it is
usable from where ratchet was run. Only `record-run` and `drive` write anything.

These are the record's own subcommands, which need no box, carry or driver;
`python -m record.cli` runs them alone.
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
import sys
from collections.abc import Callable, Iterable, Mapping, Sequence
from pathlib import Path

from . import derive, git, lint, schemas, tree
from .run_record import write_run_record
from .tree import Json

type Show = Callable[[Path], str]
type Commands = argparse._SubParsersAction[
    argparse.ArgumentParser
]  # pyright: ignore[reportPrivateUsage]

# The commands that only read the record, each with its one-line summary.
READS: Sequence[tuple[str, str]] = [
    ("lint", "one line per problem; exit 1 if any"),
    ("status", "one line per question and answer: path, state"),
    ("next", "one line per ready action: action, role, path; accept first, propose last"),
    ("runs", "one line per run record"),
    (
        "spend",
        "the limit in force, in its unit, and both sums; exit 1 if none remains or no limit",
    ),
    (
        "edits-after-acceptance",
        "every change but an addition that git holds to a record; exit 1 if any",
    ),
]


def parser(description: str | None = __doc__) -> tuple[argparse.ArgumentParser, Commands]:
    """`ratchet`'s parser with its `--root` and no subcommand yet, and where they are added."""
    found = argparse.ArgumentParser(prog="ratchet", description=description)
    _ = found.add_argument("--root", default="questions", help="the tree (default: questions)")
    return found, found.add_subparsers(dest="command", required=True)


def add_commands(commands: Commands) -> None:
    """Add the record's subcommands: those that read it, and `record-run`."""
    for name, summary in READS:
        _ = commands.add_parser(name, help=summary)
    record = commands.add_parser("record-run", help="write the next run record in DIR")
    _ = record.add_argument("dir", type=Path, metavar="DIR", help="the q= or a= directory run on")
    _ = record.add_argument("--role", required=True, choices=derive.ROLES)
    _ = record.add_argument("--agent", required=True, help="the run's agent or session id")
    _ = record.add_argument("--started", required=True, help="ISO 8601 timestamp")
    _ = record.add_argument("--minutes", required=True, type=float)
    _ = record.add_argument("--tokens", required=True, type=int)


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
    errors = list(schemas.validator("run").iter_errors(record))
    for error in errors:
        print(f"ratchet: {error.json_path}: {error.message}", file=sys.stderr)
    if errors:
        return 1
    emit([{"path": str(write_run_record(directory, record))}])
    return 0


def report_edits_after_acceptance(root: tree.Node, shown: Show) -> int:
    """The additions-only scan: every commit that changed or removed a file beneath a `q=`
    directory of the tree, one line per file. While only the driver's carry writes the
    record, records are only ever added and this prints nothing."""
    changes = git.changes(root.path, "q=*")
    emit({**change, "path": shown(change["path"])} for change in changes)
    return 1 if changes else 0


def shower(root_arg: str, root: Path) -> Show:
    """Show a path beneath the tree's `root` as a path from where the tree was named `root_arg`."""

    def shown(path: Path) -> str:
        return os.path.normpath(os.path.join(root_arg, path.relative_to(root)))

    return shown


def run(args: argparse.Namespace) -> int:
    """Run the record's subcommand that `args` names."""
    if args.command == "record-run":
        return record_run(args)
    root = tree.committed(Path(args.root).resolve())
    shown = shower(args.root, root.path)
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
        case "runs":
            emit(run_row(node, name, shown) for node, name in derive.run_records(root))
            return 0
        case "spend":
            spend = derive.spend(root)
            emit([spend])
            exhausted = spend["remaining"] is None or spend["remaining"] <= 0
            return 1 if exhausted else 0
        case "edits-after-acceptance":
            return report_edits_after_acceptance(root, shown)
        case other:
            raise AssertionError(other)


def run_row(node: tree.Node, name: str, shown: Show) -> Mapping[str, object]:
    record = node.records[name]
    fields: Mapping[str, object] = record if isinstance(record, Mapping) else {}
    return {"path": shown(node.path / name), **fields}


def main(argv: Sequence[str] = sys.argv[1:]) -> int:
    found, commands = parser()
    add_commands(commands)
    return run(found.parse_args(argv))


if __name__ == "__main__":
    sys.exit(main())
