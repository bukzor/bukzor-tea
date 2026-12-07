import canvas
from tea import browser, tea
from tea.monitor import Showed
from tea.testing import records, run
from tea.trace import Divergence, replay
from traces import RUN_PAUSE_STEP, key

RUN_THEN_STEP = (
    tea.Sample(tea.Time(tea.Instant(5000)), browser.KeyDown(browser.Key("r"))),
    tea.First(tea.Sample(tea.Time(tea.Instant(5016)), browser.Frame())),
    tea.Sample(tea.Time(tea.Instant(5020)), browser.KeyDown(browser.Key("."))),
)

RESUME_AND_UNBOUND_WHILE_RUNNING_THEN_HELP = (
    (5000, (key("r"),)),
    (5016, (browser.Frame(),)),
    (5020, (key("r"),)),  # resume, while running: unchanged
    (5032, (browser.Frame(),)),
    (5040, (key("x"),)),  # bound to nothing: unchanged
    (5044, (browser.Frame(),)),
    (5048, (key("?"),)),  # help, open
    (5056, (key("?"),)),  # help, closed
)

HELP = ("Space  pause or run", "r  run", ".  one frame on, paused", "?  this help")

STEPPED = Showed("clock", canvas.Duration(36))
"""The clock, paused one frame on at 5020, having run from 5000 to 5016."""


class DescribeCanvas:
    def it_holds_frames_only_while_it_runs_and_shows_the_time_its_clock_reads(self):
        world = run(canvas.CANVAS, RUN_PAUSE_STEP)

        paused = (tea.Time, browser.KeyDown)
        running = (*paused, browser.Frame)
        assert world.held == [paused, running, paused, running]
        assert [view.shader.time for view in world.shown] == [0, 16, 32, 40, 56, 72]

    def it_ignores_resume_while_running_and_a_key_bound_to_nothing_and_shows_help(
        self,
    ):
        world = run(canvas.CANVAS, RESUME_AND_UNBOUND_WHILE_RUNNING_THEN_HELP)

        assert [(view.shader.time, view.help) for view in world.shown] == [
            *((0, None), (16, None), (32, None), (44, None)),
            *((44, HELP), (44, None)),
        ]

    def it_monitors_its_clock_apart_and_the_clock_replays_alone(self):
        trace = records(canvas.CANVAS, RUN_THEN_STEP, "clock")

        assert list(replay(canvas.Clock(step_ms=canvas.Duration(16)), trace)) == []
        assert list(replay(canvas.Clock(step_ms=canvas.Duration(17)), trace)) == [
            Divergence(STEPPED, canvas.Duration(37))
        ]
