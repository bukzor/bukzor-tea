"""Replay trace files by the procedure of `spec/README.md`, "Replaying a trace".

usage: uv run python replay.py [TRACE.jsonl...]

With no arguments it replays every file under `spec/*/traces/`. A trace's
program is the one its directory names. Prints `path: ok` for each trace that
replays exactly, and for the first one that does not, the spec's report, then
exits 1.
"""

import json
import sys
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, fields, is_dataclass
from pathlib import Path
from typing import Literal, Never, TypeIs, override

import ask
import canvas
from tea import host
from tea.host import Data
from tea.loop import Arrival, CommandNumber, Refresh, Response, step
from tea.machine import Machine

load_json: Callable[[str], object] = json.loads  # typed `object`, not `Any`
get_field: Callable[[object, str], object] = getattr  # likewise

SPEC = Path(__file__).parent.parent / "spec"


# The wire: how a trace writes a value as data, and how data is compared.


def equal(a: Data, b: Data) -> bool:
    """The spec's equality of data, which is not Python's `==`.

    `True == 1` in Python, and here they differ: two data are equal only when
    they are the same kind of JSON value. Dicts compare in any key order.
    """
    match a, b:
        case list(), list():
            return len(a) == len(b) and all(map(equal, a, b))
        case dict(), dict():
            return a.keys() == b.keys() and all(equal(a[key], b[key]) for key in a)
        case _:
            return type(a) is type(b) and a == b


def is_sequence(value: object) -> TypeIs[Sequence[object]]:
    return isinstance(value, list | tuple)


def is_mapping(value: object) -> TypeIs[Mapping[str, object]]:
    """A dict is a mapping from str. Assumed, not checked: the checker cannot read
    a dict's keys, and it is asked only of what `json.loads` gave, whose keys are
    always str.
    """
    return isinstance(value, dict)


def encode(value: object) -> Data:
    """`value` as data. A record (a dataclass) is a dict of its fields, and a
    sequence is a list.
    """
    if value is None or isinstance(value, bool | int | str):
        return value
    elif is_sequence(value):
        return [encode(item) for item in value]
    elif is_dataclass(value):
        return {f.name: encode(get_field(value, f.name)) for f in fields(value)}
    else:
        raise AssertionError(value)


def encode_tagged(value: object) -> Data:
    """A value whose class is the point, a command or a subscription, as data
    tagged with its class's name: the name alone if the class has no field, else a
    dict of it to its one field, tagged the same way. Any other value is as
    `encode` has it.
    """
    if not is_dataclass(value):
        return encode(value)
    name = type(value).__name__
    match fields(value):
        case ():
            return name
        case (field,):
            return {name: encode_tagged(get_field(value, field.name))}
        case many:
            raise AssertionError(value, many)


def as_data(value: object) -> Data:
    """`value`, a parsed JSON value, checked to be data: no float anywhere."""
    if value is None or isinstance(value, bool | int | str):
        return value
    elif is_sequence(value):
        return [as_data(item) for item in value]
    elif is_mapping(value):
        return {key: as_data(item) for key, item in value.items()}
    else:
        raise AssertionError(value)


# The replay: a trace's lines, one call of `step` each.


def parse_edge_in(
    data: Data, subscriptions: Sequence[host.Subscription[object]]
) -> Arrival | Refresh:
    """A line's `edge_in`, `data`, as the loop's edge-input. An event names one of
    `subscriptions`, those the previous line kept running.
    """
    match data:
        case None:
            return Refresh()
        case {"event": {"subscription": named, "value": value}}:
            (subscription,) = [
                s for s in subscriptions if equal(encode_tagged(s), named)
            ]
            return host.Event(subscription, value)
        case {"response": {"number": int(number), "outcome": outcome}}:
            return Response(CommandNumber(number), outcome)
        case _:
            raise AssertionError(data)


def canvas_level(level: Data) -> canvas.World:
    match level:
        case {"now": int(now)}:
            return canvas.World(host.Instant(now))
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


type OutputName = Literal["edge_out", "subscriptions", "view"]
"""What a line records of a call's output, besides its input."""


@dataclass(frozen=True)
class Divergence:
    """The spec's report: the first line whose output was not the trace's."""

    line: int
    differed: OutputName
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


def replay[State, Message, LevelInput, View, Command: host.Command[object] = Never](
    program: Machine[State, Message, LevelInput, View, Command],
    level_of: Callable[[Data], LevelInput],
    lines: Sequence[str],
) -> Divergence | None:
    """The first divergence of `program` from the trace `lines`, or None if it
    replays them exactly. Nothing is supplied that the trace does not hold.
    """
    loop_state = None
    subscriptions: Sequence[host.Subscription[object]] = ()
    for line_number, line in enumerate(lines, start=1):
        r = parse_record(line)
        loop_state, out = step(
            program,
            loop_state,
            parse_edge_in(r.edge_in, subscriptions),
            level_of(r.level_in),
        )
        subscriptions = out.subscriptions
        edge_out: Data = [
            {"number": sent.number, "command": encode_tagged(sent.command)}
            for sent in out.sent
        ]
        outputs: list[tuple[OutputName, Data, Data]] = [
            ("edge_out", edge_out, r.edge_out),
            (
                "subscriptions",
                [encode_tagged(s) for s in subscriptions],
                r.subscriptions,
            ),
            ("view", encode(out.view), r.view),
        ]
        for differed, ours, trace in outputs:
            if not equal(ours, trace):
                return Divergence(line_number, differed, ours, trace)
    return None


def replay_file(path: Path) -> Divergence | None:
    """Replay the trace at `path`, as the program its directory names."""
    lines = path.read_text(encoding="utf-8").splitlines()
    match path.parent.parent.name:
        case "canvas":
            return replay(canvas.CANVAS, canvas_level, lines)
        case "ask":
            return replay(ask.ASKER, ask_level, lines)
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
