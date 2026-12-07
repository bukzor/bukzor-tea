from collections.abc import Callable

import pytest

import canvas
from tea import browser, tea
from tea.monitor import Record
from tea.testing import Given, as_written_and_reference, records, run
from tea.trace import Divergence, as_json, from_json, replay
from traces import CANVAS_KNOWN, KEY_AND_FRAME_TOGETHER, RUN_PAUSE_STEP

RUN_THEN_STEP = (
    tea.Sample(tea.Time(tea.Instant(5000)), browser.KeyDown(browser.Key("r"))),
    tea.Sample(tea.Time(tea.Instant(5016)), browser.Frame()),
    tea.Sample(tea.Time(tea.Instant(5020)), browser.KeyDown(browser.Key("."))),
)

STEPPED = Record(
    "clock",
    "update",
    (
        canvas.Running(tea.Instant(5000), canvas.Duration(16)),
        tea.Sample(tea.Time(tea.Instant(5020)), "step"),
    ),
    (canvas.Paused(canvas.Duration(36)), ()),
)
"""The clock, running, paused one frame on at 5020."""


class DescribeCanvas:
    def it_holds_frames_only_while_it_runs_and_shows_the_time_its_clock_reads(self):
        host = run(canvas.CANVAS, RUN_PAUSE_STEP)

        keys, time, frames = browser.KeyDown, tea.Time, browser.Frame
        assert host.reconciled == [
            (time, keys),
            (time, keys, frames),
            (time, keys),
            (time, keys, frames),
        ]
        assert [view.shader.time for view in host.drawn] == [0, 16, 32, 40, 56, 72]

    @pytest.mark.parametrize(
        ("both", "messages"),
        [
            pytest.param(
                lambda: as_written_and_reference(canvas.CANVAS, RUN_PAUSE_STEP),
                7,
                id="run, paused and stepped",
            ),
            pytest.param(
                lambda: as_written_and_reference(canvas.CANVAS, KEY_AND_FRAME_TOGETHER),
                5,
                id="a key and a frame together",
            ),
        ],
    )
    def it_is_given_what_its_reference_is_given(
        self, both: Callable[[], tuple[Given, Given]], messages: int
    ):
        as_written, reference = both()

        assert len(as_written[0]) == messages
        assert as_written == reference

    def it_reproduces_its_trace_read_back_from_json_lines(self):
        lines = [as_json(r) for r in records(canvas.CANVAS, RUN_THEN_STEP, "canvas")]
        trace = [from_json(line, CANVAS_KNOWN) for line in lines]

        assert {r.function for r in trace} == {
            "init",
            "update",
            "view",
            "subscriptions",
        }
        assert list(replay(canvas.CANVAS, trace)) == []

    def it_monitors_its_clock_apart_and_the_clock_replays_alone(self):
        trace = records(canvas.CANVAS, RUN_THEN_STEP, "clock")

        assert list(replay(canvas.Clock(step_ms=canvas.Duration(16)), trace)) == []
        assert list(replay(canvas.Clock(step_ms=canvas.Duration(17)), trace)) == [
            Divergence(STEPPED, (canvas.Paused(canvas.Duration(37)), ()))
        ]
