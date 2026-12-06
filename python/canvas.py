"""The pausable shader canvas, edges only; a resume waits for the next frame.

Only the clock and the help hold state, so only they are machines. The keymap
and the shader are a function and a record.
"""

from collections.abc import Sequence
from dataclasses import dataclass, replace
from typing import Literal, Never, NewType, override

from tea import browser, tea

type Action = Literal["toggle", "resume", "step", "help"]
Duration = NewType("Duration", int)  # an elapsed time, in whole ms
type Lines = tuple[str, ...]


@dataclass(frozen=True)
class Binding:
    key: browser.Key
    action: Action
    description: str


type Bindings = tuple[Binding, ...]

BINDINGS: Bindings = (
    Binding(browser.Key(" "), "toggle", "pause or run"),
    Binding(browser.Key("r"), "resume", "run"),
    Binding(browser.Key("."), "step", "one frame on, paused"),
    Binding(browser.Key("?"), "help", "this help"),
)

type Frame = tea.Event[browser.Frames, tea.Instant]
type Message = tea.Event[browser.KeyDowns, browser.Key] | Frame
"""A key went down, or a frame came."""


# 1. The keymap: a raw key-down becomes an action, or nothing.
def keymap(bindings: Bindings, key: browser.Key) -> Action | None:
    return next((b.action for b in bindings if b.key == key), None)


# 2. The pausable clock: the only part that knows about pausing.
@dataclass(frozen=True)
class Paused:
    shows: Duration  # the time it reads


@dataclass(frozen=True)
class Running:
    shows: Duration  # the time it reads
    last_frame: tea.Instant | None  # None until the first frame since it ran


type ClockState = Paused | Running


@dataclass(frozen=True)
class Clock(tea.Machine[ClockState, Action | Frame, Duration]):
    """Its messages are actions and frames; its view the time it reads."""

    step_ms: Duration  # how far "step" moves it

    @override
    def init(self) -> tea.Next[ClockState]:
        return Paused(Duration(0)), ()

    @override
    def update(
        self, state: ClockState, message: Action | Frame
    ) -> tea.Next[ClockState]:
        match message, state:
            case "toggle", Running(shows):
                return Paused(shows), ()
            case (("toggle" | "resume"), Paused(shows)):
                return Running(shows, last_frame=None), ()
            case "step", _:
                return Paused(Duration(state.shows + self.step_ms)), ()
            case tea.Event(browser.Frames(), now), Running(shows, None):
                return Running(shows, last_frame=now), ()
            case tea.Event(browser.Frames(), now), Running(shows, int(last)):
                return Running(Duration(shows + now - last), last_frame=now), ()
            case _:
                return state, ()

    @override
    def view(self, state: ClockState) -> Duration:
        return state.shows

    @override
    def subscriptions(self, state: ClockState) -> Sequence[browser.Frames]:
        """While it runs, a frame for each one drawn."""
        return (browser.Frames(),) if isinstance(state, Running) else ()


# 3. The shader: it is given a time, and has never heard of pausing.
@dataclass(frozen=True)
class ShaderUniforms:
    """The uniforms the shader draws from."""

    time: Duration


# 4. The help: open or closed, and its lines come from the keybinds.
type HelpState = Literal["open", "closed"]


@dataclass(frozen=True)
class Help(tea.Machine[HelpState, Action, Lines | None]):
    bindings: Bindings

    @override
    def init(self) -> tea.Next[HelpState]:
        return "closed", ()

    @override
    def update(self, state: HelpState, action: Action) -> tea.Next[HelpState]:
        match action, state:
            case "help", "open":
                return "closed", ()
            case "help", "closed":
                return "open", ()
            case _:
                return state, ()

    @override
    def subscriptions(self, state: HelpState) -> Sequence[Never]:
        return ()

    @override
    def view(self, state: HelpState) -> Lines | None:
        if state == "open":
            return tuple(
                f"{'Space' if b.key == ' ' else b.key}  {b.description}"
                for b in self.bindings
            )
        else:
            return None


# The wiring, by hand: this is the whole outer program.
@dataclass(frozen=True)
class State:
    clock: ClockState
    help: HelpState


@dataclass(frozen=True)
class View:
    shader: ShaderUniforms
    help: Lines | None


@dataclass(frozen=True)
class Canvas(tea.Machine[State, Message, View]):
    clock: Clock
    help: Help

    @override
    def init(self) -> tea.Next[State]:
        clock, clock_out = self.clock.init()
        help, help_out = self.help.init()
        return State(clock, help), (*clock_out, *help_out)

    @override
    def update(self, state: State, msg: Message) -> tea.Next[State]:
        match msg:
            case tea.Event(browser.KeyDowns(), key):
                action = keymap(self.help.bindings, key)
            case tea.Event(browser.Frames()):
                clock, clock_out = self.clock.update(state.clock, msg)
                return replace(state, clock=clock), clock_out
        if action is None:
            return state, ()
        else:
            clock, clock_out = self.clock.update(state.clock, action)
            help, help_out = self.help.update(state.help, action)
            return State(clock, help), (*clock_out, *help_out)

    @override
    def subscriptions(self, state: State) -> Sequence[tea.Subscription[object]]:
        """Key-downs always, and whatever the clock and the help demand."""
        return (
            browser.KeyDowns(),
            *self.clock.subscriptions(state.clock),
            *self.help.subscriptions(state.help),
        )

    @override
    def view(self, state: State) -> View:
        return View(
            ShaderUniforms(self.clock.view(state.clock)),
            self.help.view(state.help),
        )


# 16 ms: a frame at 60 Hz
CANVAS = Canvas(Clock(step_ms=Duration(16)), Help(BINDINGS))
