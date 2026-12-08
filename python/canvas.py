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
type AtClock = Literal[0]
type AtHelp = Literal[1]
CLOCK: AtClock = 0  # the clock's place among the parts
HELP: AtHelp = 1  # the help's place
type TimeAtKeyDown = tea.Sample[tea.Time, browser.KeyDown]
type State = tuple[ClockState, HelpState]
type PartMessage = tea.Placed[AtClock, ClockMessage] | tea.Placed[AtHelp, Action]
type Views = tuple[tea.Placed[AtClock, Duration], tea.Placed[AtHelp, Lines | None]]


@dataclass(frozen=True)
class View:
    shader: ShaderUniforms
    help: Lines | None


@dataclass(frozen=True)
class Canvas(tea.Parent[State, TimeAtKeyDown, PartMessage, Views, View]):
    """Its clock and its help, side by side; and the bindings its keymap looks
    each key up in.
    """

    clock: tea.Machine[ClockState, ClockMessage, Duration]
    help: Help
    bindings: Bindings

    @property
    @override
    def parts(self):
        return tea.MachinePair(self.clock, self.help)

    @override
    def handed(self, message: TimeAtKeyDown) -> Sequence[PartMessage]:
        """A key's action: to the clock, with the time; to the help, alone."""
        match keymap(self.bindings, message.at.key):
            case None:
                return ()
            case action:
                return (
                    tea.Placed(CLOCK, tea.Sample(message.reading, action)),
                    tea.Placed(HELP, action),
                )

    @override
    def own_subscriptions(
        self, state: State
    ) -> Sequence[tea.Subscription[TimeAtKeyDown]]:
        """The time at each key-down."""
        return (tea.Sampled(tea.Time, at=browser.KeyDown),)

    @override
    def view_of(self, views: Views) -> View:
        clock, help = views
        return View(ShaderUniforms(clock.value), help.value)


# 16 ms: a frame at 60 Hz
CANVAS = Canvas(
    tea.Monitor("clock", Clock(step_ms=Duration(16))), Help(BINDINGS), BINDINGS
)
