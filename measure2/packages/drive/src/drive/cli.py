"""ratchet [--root DIR] SUBCOMMAND: read a tree of questions and answers; JSON lines on stdout.

The tree read is the record: `DIR` as committed at `HEAD`, never the working
tree. Every path printed is `DIR` joined with the path beneath it, so it is
usable from where ratchet was run. Only `record-run` and `drive` write anything.
"""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence
from pathlib import Path

from carry import cli as carry_cli
from record import cli as record_cli
from record import derive, tree

from . import drive


def parse_args(argv: Sequence[str]) -> argparse.Namespace:
    parser, commands = record_cli.parser(__doc__)
    record_cli.add_commands(commands)
    _ = commands.add_parser(
        "checks",
        help="rerun every check, boxed; exit 1 if one disagrees with a holding or failing answer",
    )
    carry_cli.add_command(commands)
    _ = commands.add_parser(
        "drive",
        help="one turn: launch the first ready action and record it",
        description=drive.__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    return parser.parse_args(argv)


def run_checks(root: tree.Node, record: tree.Files, shown: record_cli.Show) -> int:
    """Rerun each answer's check as the driver does, in the box on a throwaway copy of its view."""
    disagree = False
    for node in tree.walk(root):
        if node.kind != "a" or "check" not in node.files:
            continue
        state = derive.answer_state(node)
        ran = drive.rerun_check(root.path, record, node.path)
        disagree |= state in ("holds", "fails") and ran["exit"] != 0
        record_cli.emit([{"path": shown(node.path), "state": state, **ran}])
    return 1 if disagree else 0


def main(argv: Sequence[str] = sys.argv[1:]) -> int:
    args = parse_args(argv)
    match args.command:
        case "drive":
            rows, status = drive.turn(args.root)
            record_cli.emit(rows)
            return status
        case "status":
            status = record_cli.run(args)
            big = drive.watch(tree.committed(Path(args.root).resolve()))
            return 1 if big.level == "stop" else status
        case "carry":
            return carry_cli.run(args)
        case "checks":
            path = Path(args.root).resolve()
            record = tree.committed_files(path)
            root = tree.from_files(path, record)
            return run_checks(root, record, record_cli.shower(args.root, root.path))
        case _:
            return record_cli.run(args)


if __name__ == "__main__":
    sys.exit(main())
