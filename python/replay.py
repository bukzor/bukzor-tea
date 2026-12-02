"""Replay trace files by the procedure of `spec/README.md`, "Replaying a trace".

usage: uv run python replay.py [TRACE.jsonl...]

With no arguments it replays every file under `spec/*/traces/`. A trace's
program is the one its directory names. Prints `path: ok` for each trace that
replays exactly, and for the first one that does not, the spec's report, then
exits 1.
"""

import json
import sys
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import TypeIs

import ask
import canvas
from tea import Arrival, Data, Dispatch, Msg, Program, Reply, equal, start, step

SPEC = Path(__file__).parent.parent / "spec"


@dataclass(frozen=True)
class Record:
    """One line of a trace: what a call of `step` was given and returned."""

    edge_in: Arrival
    level_in: Data
    edge_out: Data
    subscriptions: Data
    view: Data


@dataclass(frozen=True)
class Divergence:
    """The spec's report: the first line whose output was not the trace's."""

    line: int
    differed: str  # "edge_out", "subscriptions" or "view"
    ours: Data
    trace: Data

    def __str__(self) -> str:
        return (
            f"line {self.line}: {self.differed} differs\n"
            f"  step:  {json.dumps(self.ours)}\n"
            f"  trace: {json.dumps(self.trace)}"
        )


def is_list(value: object) -> TypeIs[list[object]]:
    return isinstance(value, list)


def is_dict(value: object) -> TypeIs[dict[str, object]]:
    return isinstance(value, dict)


def as_data(value: object) -> Data:
    """`value`, a parsed JSON value, checked to be data: no float anywhere."""
    if value is None or isinstance(value, bool | int | str):
        return value
    elif is_list(value):
        return [as_data(item) for item in value]
    elif is_dict(value):
        return {key: as_data(item) for key, item in value.items()}
    else:
        raise AssertionError(value)


def parse_arrival(edge_in: Data) -> Arrival:
    match edge_in:
        case None:
            return None
        case {"dispatch": {"route": str(route), "value": value}}:
            return Dispatch(Msg(route, value))
        case {"reply": {"tag": int(tag), "value": value}}:
            return Reply(tag, value)
        case _:
            raise AssertionError(edge_in)


def parse_record(line: str) -> Record:
    match as_data(json.loads(line)):
        case {
            "edge_in": edge_in,
            "level_in": level_in,
            "edge_out": edge_out,
            "level_out": {"subscriptions": subscriptions, "view": view},
        }:
            return Record(
                parse_arrival(edge_in), level_in, edge_out, subscriptions, view
            )
        case record:
            raise AssertionError(record)


def replay[State](program: Program[State], lines: Sequence[str]) -> Divergence | None:
    """The first divergence of `program` from the trace `lines`, or None if it
    replays them exactly. Nothing is supplied that the trace does not hold.
    """
    loop = start(program)
    for number, line in enumerate(lines, start=1):
        r = parse_record(line)
        loop, out = step(program, loop, r.edge_in, r.level_in)
        edge_out: Data = [
            {"tag": sent.tag, "reply": sent.reply, "request": sent.request}
            for sent in out.edge_out
        ]
        for differed, ours, trace in (
            ("edge_out", edge_out, r.edge_out),
            ("subscriptions", out.subscriptions, r.subscriptions),
            ("view", out.view, r.view),
        ):
            if not equal(ours, trace):
                return Divergence(number, differed, ours, trace)
    return None


def replay_file(path: Path) -> Divergence | None:
    """Replay the trace at `path`, as the program its directory names."""
    lines = path.read_text(encoding="utf-8").splitlines()
    match path.parent.parent.name:
        case "canvas":
            return replay(canvas.PROGRAM, lines)
        case "ask":
            return replay(ask.PROGRAM, lines)
        case name:
            raise AssertionError(name, path)


def main() -> int:
    paths = [Path(arg) for arg in sys.argv[1:]] or sorted(SPEC.glob("*/traces/*.jsonl"))
    for path in paths:
        divergence = replay_file(path)
        if divergence is None:
            print(f"{path}: ok")
        else:
            print(f"{path}: {divergence}")
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
