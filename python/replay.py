"""Replay trace files by the procedure of `spec/README.md`, "Replaying a trace".

usage: uv run python replay.py [TRACE.jsonl...]

With no arguments it replays every file under `spec/*/traces/`. A trace's
program is the one its directory names. Prints `path: ok` for each trace that
replays exactly, and for the first one that does not, the spec's report, then
exits 1.
"""

import json
import sys
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Never, override

import ask
import canvas
from tea.sources import sources
from tea.tea import (
    Arrival,
    Machine,
    Refresh,
    Request,
    RequestNumber,
    Response,
    step,
)
from tea.wire import Data, Kind, as_data, decode, encode, encode_kind, equal

load_json: Callable[[str], object] = json.loads  # typed `object`, not `Any`

SPEC = Path(__file__).parent.parent / "spec"


@dataclass(frozen=True)
class Wire[Message, Level]:
    """What a trace's lines need, to be read as one program's inputs: the kinds
    of message it accepts, by name, and its level-input.
    """

    kinds: Sequence[Kind[Message]]
    level: Callable[[Data], Level]

    def arrival(self, edge_in: Data) -> Arrival[Message] | Refresh:
        match edge_in:
            case None:
                return Refresh()
            case {"message": {"kind": str(name), "value": value}}:
                kind = {kind.__name__: kind for kind in self.kinds}[name]
                return decode(kind, value)
            case {"response": {"number": int(number), "outcome": outcome}}:
                return Response(RequestNumber(number), outcome)
            case _:
                raise AssertionError(edge_in)


def canvas_level(level: Data) -> canvas.World:
    match level:
        case {"now": int(now)}:
            return canvas.World(sources.Instant(now))
        case _:
            raise AssertionError(level)


def ask_level(level: Data) -> None:
    assert level is None, level


@dataclass(frozen=True)
class Record:
    """One line of a trace: what a call of `step` was given and returned."""

    edge_in: Data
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

    @override
    def __str__(self) -> str:
        return (
            f"line {self.line}: {self.differed} differs\n"
            f"  step:  {json.dumps(self.ours)}\n"
            f"  trace: {json.dumps(self.trace)}"
        )


def parse_record(line: str) -> Record:
    match as_data(load_json(line)):
        case {
            "edge_in": edge_in,
            "level_in": level_in,
            "edge_out": edge_out,
            "level_out": {"subscriptions": subscriptions, "view": view},
        }:
            return Record(edge_in, level_in, edge_out, subscriptions, view)
        case record:
            raise AssertionError(record)


def replay[State, Message, Level, View, Command: sources.Command[object] = Never](
    program: Machine[State, Message, Level, View, Request[Command, Message]],
    wire: Wire[Message, Level],
    lines: Sequence[str],
) -> Divergence | None:
    """The first divergence of `program` from the trace `lines`, or None if it
    replays them exactly. Nothing is supplied that the trace does not hold.
    """
    loop_state = None
    for line_number, line in enumerate(lines, start=1):
        r = parse_record(line)
        arrival, level = wire.arrival(r.edge_in), wire.level(r.level_in)
        loop_state, out = step(program, loop_state, arrival, level)
        edge_out: Data = [
            {
                "number": sent.number,
                "command": encode_kind(sent.request.command),
                "response_as": encode(sent.request.response_as),
            }
            for sent in out.sent
        ]
        subscriptions: Data = [encode_kind(s) for s in out.subscriptions]
        for differed, ours, trace in (
            ("edge_out", edge_out, r.edge_out),
            ("subscriptions", subscriptions, r.subscriptions),
            ("view", encode(out.view), r.view),
        ):
            if not equal(ours, trace):
                return Divergence(line_number, differed, ours, trace)
    return None


def replay_file(path: Path) -> Divergence | None:
    """Replay the trace at `path`, as the program its directory names."""
    lines = path.read_text(encoding="utf-8").splitlines()
    match path.parent.parent.name:
        case "canvas":
            return replay(canvas.CANVAS, Wire([canvas.KeyDown], canvas_level), lines)
        case "ask":
            return replay(ask.ASKER, Wire([ask.Ask, ask.Answer], ask_level), lines)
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
