import canvas
from tea import browser, tea
from tea.monitor import Showed
from tea.testing import records, run
from tea.trace import Divergence, replay
from traces import RUN_PAUSE_STEP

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

        keys = tea.Sampled(tea.Time, at=browser.KeyDown)
        frames = tea.Sampled(tea.Time, at=browser.Frame)
        assert world.held == [(keys,), (keys, frames), (keys,), (keys, frames)]
        assert [view.shader.time for view in world.shown] == [0, 16, 32, 40, 56, 72]

    def it_monitors_its_clock_apart_and_the_clock_replays_alone(self):
        trace = records(canvas.CANVAS, RUN_THEN_STEP, "clock")

        assert list(replay(canvas.Clock(step_ms=canvas.Duration(16)), trace)) == []
        assert list(replay(canvas.Clock(step_ms=canvas.Duration(17)), trace)) == [
            Divergence(STEPPED, canvas.Duration(37))
        ]
