"""The pausable shader canvas: four small parts, wired by hand into one program.

Only the clock and the help hold state, so only they are machines. The keymap
and the shader are a function and a record.
"""

from collections.abc import Sequence
from dataclasses import dataclass, replace
from typing import Literal, Never, NewType, override

from tea import tea
from tea.sources import browser, sources

type Command = Literal["toggle", "resume", "step", "help"]
Duration = NewType("Duration", int)  # an elapsed time, in whole ms
type Lines = tuple[str, ...]


@dataclass(frozen=True)
class Binding:
    key: browser.Key
    command: Command
    help: str


type Bindings = tuple[Binding, ...]

BINDINGS: Bindings = (
    Binding(browser.Key(" "), "toggle", "pause or run"),
    Binding(browser.Key("r"), "resume", "run"),
    Binding(browser.Key("."), "step", "one frame on, paused"),
    Binding(browser.Key("?"), "help", "this help"),
)


type Message = sources.Event[browser.KeyDowns, browser.Key]
"""The canvas's one kind of message: a key went down."""


@dataclass(frozen=True)
class World:
    """The canvas's level-input: the world's clock reading."""

    now: sources.Instant


# 1. The keymap: a raw key-down becomes a command, or nothing.
def keymap(bindings: Bindings, key: browser.Key) -> Command | None:
    return next((b.command for b in bindings if b.key == key), None)


# 2. The pausable clock: the only part that knows about pausing.
@dataclass(frozen=True)
class ClockState:
    origin: sources.Instant  # the world's reading at which this clock reads zero
    # None while running; else the world's reading it stopped at
    frozen: sources.Instant | None


@dataclass(frozen=True)
class Clock(tea.Machine[ClockState, Command, sources.Instant, Duration]):
    """Its edge-input is a command, its level-input the world's reading, and its
    view the time it reads.
    """

    step_ms: Duration  # how far "step" moves it

    @override
    def init(self, now: sources.Instant) -> tea.Next[ClockState]:
        return ClockState(origin=now, frozen=now), ()  # paused, at zero

    @override
    def update(
        self, state: ClockState, command: Command, now: sources.Instant
    ) -> tea.Next[ClockState]:
        match command, state.frozen:
            case "toggle", None:
                return replace(state, frozen=now), ()
            case (("toggle" | "resume"), int(frozen)):
                return (
                    ClockState(
                        sources.Instant(state.origin + (now - frozen)), frozen=None
                    ),
                    (),
                )
            case "step", frozen:
                frozen = now if frozen is None else frozen
                return replace(state, frozen=sources.Instant(frozen + self.step_ms)), ()
            case _:
                return state, ()

    @override
    def view(self, state: ClockState, now: sources.Instant) -> Duration:
        return Duration((now if state.frozen is None else state.frozen) - state.origin)

    @override
    def subscriptions(
        self, state: ClockState, now: sources.Instant
    ) -> Sequence[sources.Watch]:
        """While it runs, re-read it whenever the world's clock moves."""
        return (sources.Watch(sources.Now()),) if state.frozen is None else ()


# 3. The shader: it is given a time, and has never heard of pausing.
@dataclass(frozen=True)
class ShaderUniforms:
    """The uniforms the shader draws from."""

    time: Duration


# 4. The help: open or closed, and its lines come from the keybinds.
type HelpState = Literal["open", "closed"]


@dataclass(frozen=True)
class Help(tea.Machine[HelpState, Command, None, Lines | None]):
    """It reads no level-input."""

    bindings: Bindings

    @override
    def init(self, level: None) -> tea.Next[HelpState]:
        return "closed", ()

    @override
    def update(
        self, state: HelpState, command: Command, level: None
    ) -> tea.Next[HelpState]:
        match command, state:
            case "help", "open":
                return "closed", ()
            case "help", "closed":
                return "open", ()
            case _:
                return state, ()

    @override
    def subscriptions(self, state: HelpState, level: None) -> Sequence[Never]:
        return ()

    @override
    def view(self, state: HelpState, level: None) -> Lines | None:
        if state == "open":
            return tuple(
                f"{'Space' if b.key == ' ' else b.key}  {b.help}" for b in self.bindings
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
class Canvas(tea.Machine[State, Message, World, View]):
    bindings: Bindings
    clock: Clock
    help: Help

    @override
    def init(self, level: World) -> tea.Next[State]:
        clock, clock_out = self.clock.init(level.now)
        help, help_out = self.help.init(None)
        return State(clock, help), (*clock_out, *help_out)

    @override
    def update(self, state: State, msg: Message, level: World) -> tea.Next[State]:
        match msg:
            case sources.Event(browser.KeyDowns(), key):
                command = keymap(self.bindings, key)
        if command is None:
            return state, ()
        else:
            clock, clock_out = self.clock.update(state.clock, command, level.now)
            help, help_out = self.help.update(state.help, command, None)
            return State(clock, help), (*clock_out, *help_out)

    @override
    def subscriptions(
        self, state: State, level: World
    ) -> Sequence[sources.Subscription[object]]:
        """Key-downs always, and whatever the clock and the help demand."""
        return (
            browser.KeyDowns(),
            *self.clock.subscriptions(state.clock, level.now),
            *self.help.subscriptions(state.help, None),
        )

    @override
    def view(self, state: State, level: World) -> View:
        return View(
            ShaderUniforms(self.clock.view(state.clock, level.now)),
            self.help.view(state.help, None),
        )


# 16 ms: a frame at 60 Hz
CANVAS = Canvas(BINDINGS, Clock(step_ms=Duration(16)), Help(BINDINGS))
