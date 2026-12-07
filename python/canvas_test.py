from collections.abc import Callable

import pytest

import canvas
from tea import browser, tea
from tea.monitor import Showed
from tea.testing import Given, given, records, run
from tea.trace import Divergence, replay
from traces import KEY_AND_FRAME_TOGETHER, RUN_PAUSE_STEP

RUN_THEN_STEP = (
    tea.Sample(tea.Time(tea.Instant(5000)), browser.KeyDown(browser.Key("r"))),
    tea.Sample(tea.Time(tea.Instant(5016)), browser.Frame()),
    tea.Sample(tea.Time(tea.Instant(5020)), browser.KeyDown(browser.Key("."))),
)

STEPPED = Showed("clock", canvas.Duration(36))
"""The clock, paused one frame on at 5020, having run from 5000 to 5016."""


class DescribeCanvas:
    def it_holds_frames_only_while_it_runs_and_shows_the_time_its_clock_reads(self):
        world = run(canvas.CANVAS, RUN_PAUSE_STEP)

        keys, time, frames = browser.KeyDown, tea.Time, browser.Frame
        assert world.reconciled == [
            (time, keys),
            (time, keys, frames),
            (time, keys),
            (time, keys, frames),
        ]
        assert [view.shader.time for view in world.drawn] == [0, 16, 32, 40, 56, 72]

    @pytest.mark.parametrize(
        ("given", "messages"),
        [
            pytest.param(
                lambda: given(canvas.CANVAS, RUN_PAUSE_STEP),
                7,
                id="run, paused and stepped",
            ),
            pytest.param(
                lambda: given(canvas.CANVAS, KEY_AND_FRAME_TOGETHER),
                5,
                id="a key and a frame together",
            ),
        ],
    )
    def it_is_given_each_message_its_subscriptions_give(
        self, given: Callable[[], Given], messages: int
    ):
        assert len(given()[0]) == messages

    def it_monitors_its_clock_apart_and_the_clock_replays_alone(self):
        trace = records(canvas.CANVAS, RUN_THEN_STEP, "clock")

        assert list(replay(canvas.Clock(step_ms=canvas.Duration(16)), trace)) == []
        assert list(replay(canvas.Clock(step_ms=canvas.Duration(17)), trace)) == [
            Divergence(STEPPED, canvas.Duration(37))
        ]
