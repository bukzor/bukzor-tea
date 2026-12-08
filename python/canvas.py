"""The pausable shader canvas. It reads the time at each key-down, and at each
frame while it runs.

Only the clock and the help hold state, so of its parts only they are
machines. The keymap and the shader are a function and a dataclass.
"""

from collections.abc import Sequence
from dataclasses import dataclass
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
type TimeAtFrame = tea.Sample[tea.Time, browser.Frame]
type TimeAtAction = tea.Sample[tea.Time, Action]
type ClockMessage = TimeAtAction | TimeAtFrame


@dataclass(frozen=True)
class Clock(tea.Machine[ClockState, ClockMessage, Duration]):
    """Its view is the time it reads."""

    step_ms: Duration  # how far "step" moves it

    @override
    def init(self) -> ClockState:
        return Paused(Duration(0))

    @override
    def update(self, state: ClockState, message: ClockMessage) -> tea.Next[ClockState]:
        match message, state:
            case tea.Sample(tea.Time(now), "toggle"), Running(origin):
                return Paused(Duration(now - origin)), ()
            case tea.Sample(tea.Time(now), "toggle" | "resume"), Paused(shows):
                return Running(tea.Instant(now - shows), shows), ()
            case tea.Sample(tea.Time(now), "step"), Running(origin):
                return Paused(Duration(now - origin + self.step_ms)), ()
            case tea.Sample(_, "step"), Paused(shows):
                return Paused(Duration(shows + self.step_ms)), ()
            case tea.Sample(tea.Time(now), browser.Frame()), Running(origin):
                return Running(origin, Duration(now - origin)), ()
            case _:
                return state, ()

    @override
    def view(self, state: ClockState) -> Duration:
        return state.shows

    @override
    def subscriptions(
        self, state: ClockState
    ) -> Sequence[tea.Subscription[TimeAtFrame]]:
        """While it runs, the time at each frame."""
        if isinstance(state, Running):
            return (tea.Sampled(tea.Time, at=browser.Frame),)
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
    def init(self) -> HelpState:
        return "closed"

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
    def subscriptions(self, state: HelpState) -> Sequence[tea.Subscription[Never]]:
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


# The wiring: the clock and the help side by side, the keymap before them.
@dataclass(frozen=True)
class View:
    shader: ShaderUniforms
    help: Lines | None


CANVAS = tea.Parent(
    tea.MachinePair(
        tea.Monitor("clock", Clock(step_ms=Duration(16))),  # 16 ms: a frame at 60 Hz
        Help(BINDINGS),
    ),
    holds=lambda _: (tea.Sampled(tea.Time, at=browser.KeyDown),),
    handed=lambda sample: (
        (tea.Placed(0, tea.Sample(sample.reading, action)), tea.Placed(1, action))
        if (action := keymap(BINDINGS, sample.at.key)) is not None
        else ()
    ),
    shows=lambda views: View(ShaderUniforms(views[0].value), views[1].value),
)
