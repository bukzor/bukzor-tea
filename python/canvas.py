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
type TimeAtKeyDown = tea.Sample[tea.Time, browser.KeyDown]
type State = tuple[ClockState, HelpState]
type Message = (
    TimeAtKeyDown
    | tea.Placed[Literal[0], ClockMessage]
    | tea.Placed[Literal[1], Action]
)
type Caused = tea.Placed[Literal[0], Never] | tea.Placed[Literal[1], Never]


@dataclass(frozen=True)
class View:
    shader: ShaderUniforms
    help: Lines | None


@dataclass(frozen=True)
class Canvas(tea.Machine[State, Message, View, Caused]):
    """Its clock and its help, side by side; and the bindings its keymap looks
    each key up in.
    """

    clock: tea.Machine[ClockState, ClockMessage, Duration]
    help: Help
    bindings: Bindings

    @property
    def parts(self):
        return tea.MachinePair(self.clock, self.help)

    @override
    def init(self) -> State:
        return self.parts.init()

    @override
    def update(self, state: State, message: Message) -> tea.Next[State, Caused]:
        match message:
            case tea.Sample(tea.Time() as time, browser.KeyDown(key)):
                action = keymap(self.bindings, key)
            case _:
                return self.parts.update(state, message)
        if action is None:
            return state, ()
        else:
            state, clock_out = self.parts.update(
                state, tea.Placed(0, tea.Sample(time, action))
            )
            state, help_out = self.parts.update(state, tea.Placed(1, action))
            return state, (*clock_out, *help_out)

    @override
    def subscriptions(self, state: State) -> Sequence[tea.Subscription[Message]]:
        """The time at each key-down, and whatever its parts hold."""
        return (
            tea.Sampled(tea.Time, at=browser.KeyDown),
            *self.parts.subscriptions(state),
        )

    @override
    def view(self, state: State) -> View:
        clock, help = self.parts.view(state)
        return View(ShaderUniforms(clock.value), help.value)


# 16 ms: a frame at 60 Hz
CANVAS = Canvas(
    tea.Monitor("clock", Clock(step_ms=Duration(16))), Help(BINDINGS), BINDINGS
)
