"""ratchet [--root DIR] carry ACTION PATH COPY: what a run's copy would carry; changes nothing.

PATH is the `q=` or `a=` directory of the tree a run was launched on for
ACTION; COPY is a directory laid out as the tree is, holding what the run
left of the view it was lent. COPY is judged as `ratchet drive` judges a
run's copy: against the view of the record (`DIR` as committed at `HEAD`)
that such a run is lent, the action's write set, the repository's ignore
rules, and the bound on what a run may add.

One JSON line per path, as the path would stand in the tree: `carried`, then
each one `dropped` with its `reason`. Exit 0 if nothing was dropped, 1 if
anything was, 2 if PATH or COPY is not usable.

Not shown here: what the driver drops whole once it has judged (a run that
failed, additions that fail `lint`, an accepted verdict whose check fails its
rerun). Run alone as `python -m carry.cli`.
"""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence
from pathlib import Path

from record import cli as record_cli
from record import derive, git, tree

from . import judge, view

SUMMARY = "what a run's copy would carry, and each path dropped and why; changes nothing"


def add_command(commands: record_cli.Commands) -> None:
    """Add `carry` to `ratchet`'s subcommands."""
    parser = commands.add_parser(
        "carry",
        help=SUMMARY,
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    _ = parser.add_argument("action", metavar="ACTION", choices=sorted(derive.ROLE))
    _ = parser.add_argument("path", type=Path, metavar="PATH", help="the directory run on")
    _ = parser.add_argument("copy", type=Path, metavar="COPY", help="the run's copy of its view")


def run(args: argparse.Namespace) -> int:
    """Judge the copy that `args` names, and print what is carried and what dropped."""
    root = Path(args.root).resolve()
    path: Path = args.path.resolve()
    copy: Path = args.copy
    if not path.is_relative_to(root):
        print(f"ratchet: carry: {args.path} is not beneath {args.root}", file=sys.stderr)
        return 2
    if not copy.is_dir():
        print(f"ratchet: carry: {copy} is not a directory", file=sys.stderr)
        return 2
    directory = str(path.relative_to(root))
    repo = git.toplevel(root) or root
    prefix = "" if root == repo else str(root.relative_to(repo))
    before = view.view(tree.committed_files(root), directory, prefix)
    carried, dropped = judge.judge_copy(args.action, root, directory, before, copy.resolve())
    shown = record_cli.shower(args.root, root)
    record_cli.emit({"carried": shown(root / name)} for name in carried)
    record_cli.emit({"dropped": shown(root / name), "reason": reason} for name, reason in dropped)
    return 1 if dropped else 0


def main(argv: Sequence[str] = sys.argv[1:]) -> int:
    parser, commands = record_cli.parser()
    add_command(commands)
    return run(parser.parse_args(argv))


if __name__ == "__main__":
    sys.exit(main())
