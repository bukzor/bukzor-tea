import json
from pathlib import Path

import pytest

import ask
import canvas
from replay import (
    SPEC,
    Divergence,
    parse_ask_level,
    parse_canvas_level,
    replay,
    replay_file,
)
from tea import tea

TRACES = sorted(SPEC.glob("*/traces/*.jsonl"))


def line(
    edge_in: tea.Data,
    level_in: tea.Data,
    edge_out: tea.Data,
    subs: tea.Data,
    view: tea.Data,
) -> str:
    """One line of a trace, in the wire this package reads."""
    level_out: tea.Data = {"subscriptions": subs, "view": view}
    return json.dumps(
        {
            "edge_in": edge_in,
            "level_in": level_in,
            "edge_out": edge_out,
            "level_out": level_out,
        }
    )


def event(subscription: tea.Data, value: tea.Data) -> tea.Data:
    return {"event": {"subscription": subscription, "value": value}}


def response(number: int, outcome: tea.Data) -> tea.Data:
    return {"response": {"number": number, "outcome": outcome}}


def canvas_view(time: int, help: tea.Data = None) -> tea.Data:
    return {"shader": {"time": time}, "help": help}


KEYS: tea.Data = "KeyDowns"
WATCH_NOW: tea.Data = {"Watch": "Now"}
HELP: tea.Data = [
    "Space  pause or run",
    "r  run",
    ".  one frame on, paused",
    "?  this help",
]
CANVAS_TRACE = [
    line(None, {"now": 5000}, [], [KEYS], canvas_view(0)),
    line(event(KEYS, "r"), {"now": 5000}, [], [KEYS, WATCH_NOW], canvas_view(0)),
    line(None, {"now": 5016}, [], [KEYS, WATCH_NOW], canvas_view(16)),
    line(event(KEYS, "?"), {"now": 5020}, [], [KEYS, WATCH_NOW], canvas_view(20, HELP)),
]

ASKS: tea.Data = "Asks"
ASK_TRACE = [
    line(None, None, [{"number": 0, "command": "Hello"}], [ASKS], {"total": 0}),
    line(
        event(ASKS, 5),
        None,
        [
            {"number": 1, "command": {"Double": 5}},
            {"number": 2, "command": {"Log": 5}},
        ],
        [ASKS],
        {"total": 0},
    ),
    line(response(1, 10), None, [], [ASKS], {"total": 10}),
    line(response(2, None), None, [], [ASKS], {"total": 10}),
    line(response(1, 99), None, [], [ASKS], {"total": 10}),
]


def trace_id(path: Path) -> str:
    return str(path.relative_to(SPEC))


class DescribeReplay:
    def it_finds_traces(self):
        assert {path.parent.parent.name for path in TRACES} == {"canvas", "ask"}

    @pytest.mark.parametrize("path", TRACES, ids=[trace_id(p) for p in TRACES])
    def it_replays_every_trace_exactly(self, path: Path):
        assert replay_file(path) is None

    def it_replays_a_trace_of_each_program(self):
        assert replay(canvas.CANVAS, parse_canvas_level, CANVAS_TRACE) is None
        assert replay(ask.ASKER, parse_ask_level, ASK_TRACE) is None

    def it_refuses_an_outcome_its_command_is_not_answered_with(self):
        lines = [*ASK_TRACE[:2], line(response(2, 1), None, [], [ASKS], {"total": 0})]

        with pytest.raises(AssertionError, match="Log"):
            _ = replay(ask.ASKER, parse_ask_level, lines)

    def it_refuses_a_value_its_subscription_does_not_give(self):
        lines = [*ASK_TRACE[:1], line(event(ASKS, "5"), None, [], [ASKS], {"total": 0})]

        with pytest.raises(AssertionError, match="Asks"):
            _ = replay(ask.ASKER, parse_ask_level, lines)

    def it_reports_the_first_divergence(self):
        lines = list(CANVAS_TRACE)
        lines[2] = lines[2].replace('"time": 16', '"time": 17')

        assert replay(canvas.CANVAS, parse_canvas_level, lines) == Divergence(
            line=3,
            differed="view",
            ours={"shader": {"time": 16}, "help": None},
            trace={"shader": {"time": 17}, "help": None},
        )

    def it_holds_false_unequal_to_0(self):
        lines = list(CANVAS_TRACE)
        lines[0] = lines[0].replace('"time": 0', '"time": false')

        divergence = replay(canvas.CANVAS, parse_canvas_level, lines)

        assert divergence is not None
        assert (divergence.line, divergence.differed) == (1, "view")
