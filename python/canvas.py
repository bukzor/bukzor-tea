"""The pausable shader canvas. It reads the time at each key-down, and at each
frame while it runs.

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

type TimeAt[Value] = tea.Event[
    tea.Sampled[tea.Instant, Value], tea.Sample[tea.Instant, Value]
]
"""The time, read at an event that gave a `Value`."""
type Message = TimeAt[browser.Key] | TimeAt[None]
"""The time at a key-down, or at a frame."""


# 1. The keymap: a raw key-down becomes an action, or nothing.
def keymap(bindings: Bindings, key: browser.Key) -> Action | None:
    return next((b.action for b in bindings if b.key == key), None)


# 2. The pausable clock: the only part that knows about pausing.
@dataclass(frozen=True)
class Paused:
    shows: Duration  # the time it reads


@dataclass(frozen=True)
class Running:
    origin: tea.Instant  # the world's time at which it read zero
    shows: Duration  # the time it read at the latest reading


type ClockState = Paused | Running
type ClockMessage = tea.Sample[tea.Instant, Action] | TimeAt[None]
"""An action and the time it was taken at, or the time at a frame."""


@dataclass(frozen=True)
class Clock(tea.Machine[ClockState, ClockMessage, Duration]):
    """Its view is the time it reads."""

    step_ms: Duration  # how far "step" moves it

    @override
    def init(self) -> tea.Next[ClockState]:
        return Paused(Duration(0)), ()

    @override
    def update(self, state: ClockState, message: ClockMessage) -> tea.Next[ClockState]:
        match message, state:
            case tea.Sample(now, "toggle"), Running(origin):
                return Paused(Duration(now - origin)), ()
            case tea.Sample(now, "toggle" | "resume"), Paused(shows):
                return Running(tea.Instant(now - shows), shows), ()
            case tea.Sample(now, "step"), Running(origin):
                return Paused(Duration(now - origin + self.step_ms)), ()
            case tea.Sample(_, "step"), Paused(shows):
                return Paused(Duration(shows + self.step_ms)), ()
            case tea.Event(_, tea.Sample(now)), Running(origin):  # a frame
                return Running(origin, Duration(now - origin)), ()
            case _:
                return state, ()

    @override
    def view(self, state: ClockState) -> Duration:
        return state.shows

    @override
    def subscriptions(
        self, state: ClockState
    ) -> Sequence[tea.Sampled[tea.Instant, None]]:
        """While it runs, the time at each frame."""
        if isinstance(state, Running):
            return (tea.Sampled(tea.Time(), at=browser.Frames()),)
        else:
            return ()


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
    clock: tea.Machine[ClockState, ClockMessage, Duration]
    help: Help

    @override
    def init(self) -> tea.Next[State]:
        clock, clock_out = self.clock.init()
        help, help_out = self.help.init()
        return State(clock, help), (*clock_out, *help_out)

    @override
    def update(self, state: State, msg: Message) -> tea.Next[State]:
        match msg:
            case tea.Event(tea.Sampled(tea.Time(), at=browser.Frames())):
                clock, clock_out = self.clock.update(state.clock, msg)
                return replace(state, clock=clock), clock_out
            case tea.Event(
                tea.Sampled(tea.Time(), at=browser.KeyDowns()),
                tea.Sample(now, at=key),
            ):
                action = keymap(self.help.bindings, key)
            case _:
                raise AssertionError(msg)
        if action is None:
            return state, ()
        else:
            clock, clock_out = self.clock.update(state.clock, tea.Sample(now, action))
            help, help_out = self.help.update(state.help, action)
            return State(clock, help), (*clock_out, *help_out)

    @override
    def subscriptions(self, state: State) -> Sequence[tea.Subscription[object]]:
        """The time at each key-down, and whatever the clock and the help demand."""
        return (
            tea.Sampled(tea.Time(), at=browser.KeyDowns()),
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
CANVAS = tea.Sampling(
    tea.Monitor(
        "canvas",
        Canvas(tea.Monitor("clock", Clock(step_ms=Duration(16))), Help(BINDINGS)),
    )
)
