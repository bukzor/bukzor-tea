from collections.abc import Sequence
from dataclasses import dataclass
from typing import Never, override

import canvas
from tea import browser, tea
from tea.core.core import Running
from tea.host.host import NOBODY, Host
from tea.host.testing import World, run
from tea.record.record import Divergence, Showed, replay
from tea.record.testing import records
from traces import RUN_PAUSE_STEP, key

type Message = canvas.TimeAtKeyDown | canvas.PartMessage
type Caused = tea.Placed[int, Never]

RUN_THEN_STEP: Sequence[Message] = (
    tea.Sample(tea.Time(tea.Instant(5000)), browser.KeyDown(browser.Key("r"))),
    tea.Placed(canvas.CLOCK, tea.Sample(tea.Time(tea.Instant(5016)), browser.Frame())),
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


@dataclass(frozen=True)
class OnScreenKey:
    """A key drawn on the screen: a click on it gives `pressed`."""

    label: str
    pressed: browser.KeyDown


@dataclass(frozen=True)
class HelpShown:
    lines: canvas.Lines | None
    toggle: OnScreenKey


@dataclass(frozen=True)
class HelpWithAKey(tea.Machine[canvas.HelpState, canvas.Action, HelpShown]):
    """The canvas's help, with a "?" on the screen beside its lines."""

    help: canvas.Help

    @override
    def init(self) -> canvas.HelpState:
        return self.help.init()

    @override
    def update(
        self, state: canvas.HelpState, action: canvas.Action
    ) -> tea.Next[canvas.HelpState]:
        return self.help.update(state, action)

    @override
    def subscriptions(
        self, state: canvas.HelpState
    ) -> Sequence[tea.Subscription[Never]]:
        return self.help.subscriptions(state)

    @override
    def view(self, state: canvas.HelpState) -> HelpShown:
        return HelpShown(self.help.view(state), OnScreenKey("?", key("?")))


@dataclass(frozen=True)
class ViewWithAKey:
    shader: canvas.ShaderUniforms
    help: HelpShown


@dataclass(frozen=True)
class CanvasWithAKey(tea.Machine[canvas.State, Message, ViewWithAKey, Caused]):
    """The canvas, its help showing a "?" that is pressed as the key is. The
    key's meaning is the canvas's keymap's, so the canvas drops the help's
    place to say so: it is the world's key, not an input of the help's.
    """

    canvas: canvas.Canvas
    help: HelpWithAKey

    @override
    def init(self) -> canvas.State:
        return self.canvas.init()

    @override
    def update(
        self, state: canvas.State, message: Message
    ) -> tea.Next[canvas.State, Caused]:
        return self.canvas.update(state, message)

    @override
    def subscriptions(self, state: canvas.State) -> Sequence[tea.Subscription[Message]]:
        return self.canvas.subscriptions(state)

    @override
    def view(self, state: canvas.State) -> ViewWithAKey:
        clock, help = tea.MachinePair(self.canvas.clock, self.help).view(state)
        return ViewWithAKey(canvas.ShaderUniforms(clock.value), help.value)


class DescribeAKeyOnTheScreen:
    def it_opens_the_help_at_a_click_as_the_key_does(self):
        program = CanvasWithAKey(canvas.CANVAS, HelpWithAKey(canvas.CANVAS.help))
        world = World[ViewWithAKey]()
        host = Host(Running(program), NOBODY, world.performer)

        host.give(world.shown[-1].help.toggle.pressed)

        assert world.shown[-1].help.lines == HELP
