import json
from pathlib import Path

import pytest

import ask
import canvas
from replay import SPEC, Data, Divergence, replay, replay_file

TRACES = sorted(SPEC.glob("*/traces/*.jsonl"))


def line(
    edge_in: Data,
    edge_out: Data,
    subs: Data,
    view: Data,
) -> str:
    """One line of a trace, in the wire this package reads."""
    level_out: Data = {"subscriptions": subs, "view": view}
    return json.dumps(
        {
            "edge_in": edge_in,
            "edge_out": edge_out,
            "level_out": level_out,
        }
    )


def event(subscription: Data, value: Data) -> Data:
    return {"event": {"subscription": subscription, "value": value}}


def canvas_view(time: int, help: Data = None) -> Data:
    return {"shader": {"time": time}, "help": help}


KEYS: Data = "KeyDowns"
FRAMES: Data = "Frames"
TIME: Data = "Time"
HELP: Data = [
    "Space  pause or run",
    "r  run",
    ".  one frame on, paused",
    "?  this help",
]
READ_TIME: Data = {"Read": "Time"}
CANVAS_TRACE = [
    line(None, [], [KEYS, TIME], canvas_view(0)),
    line(event(KEYS, "r"), [READ_TIME], [KEYS, TIME], canvas_view(0)),
    line(event(TIME, 5000), [], [KEYS, TIME, FRAMES], canvas_view(0)),
    line(event(FRAMES, None), [READ_TIME], [KEYS, TIME, FRAMES], canvas_view(0)),
    line(event(TIME, 5016), [], [KEYS, TIME, FRAMES], canvas_view(16)),
    line(event(KEYS, "?"), [READ_TIME], [KEYS, TIME, FRAMES], canvas_view(16)),
    line(event(TIME, 5020), [], [KEYS, TIME, FRAMES], canvas_view(16, HELP)),
]

ASKS: Data = "Asks"
DOUBLINGS: Data = "Doublings"
ASK_TRACE = [
    line(None, ["Hello"], [ASKS, DOUBLINGS], {"total": 0}),
    line(
        event(ASKS, 5),
        [{"Double": 5}, {"Log": 5}],
        [ASKS, DOUBLINGS],
        {"total": 0},
    ),
    line(
        event(DOUBLINGS, {"n": 5, "double": 10}), [], [ASKS, DOUBLINGS], {"total": 10}
    ),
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
        assert replay(canvas.CANVAS, CANVAS_TRACE) is None
        assert replay(ask.ASKER, ASK_TRACE) is None

    def it_refuses_a_value_its_subscription_does_not_give(self):
        lines = [
            *ASK_TRACE[:1],
            line(event(ASKS, "5"), [], [ASKS, DOUBLINGS], {"total": 0}),
        ]

        with pytest.raises(AssertionError, match="Asks"):
            _ = replay(ask.ASKER, lines)

    def it_reports_the_first_divergence(self):
        lines = list(CANVAS_TRACE)
        lines[4] = lines[4].replace('"time": 16', '"time": 17')

        assert replay(canvas.CANVAS, lines) == Divergence(
            line=5,
            differed="view",
            ours={"shader": {"time": 16}, "help": None},
            trace={"shader": {"time": 17}, "help": None},
        )

    def it_holds_false_unequal_to_0(self):
        lines = list(CANVAS_TRACE)
        lines[0] = lines[0].replace('"time": 0', '"time": false')

        divergence = replay(canvas.CANVAS, lines)

        assert divergence is not None
        assert (divergence.line, divergence.differed) == (1, "view")
