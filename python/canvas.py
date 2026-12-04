"""The pausable shader canvas: four small parts, wired by hand into one program.

Only the clock and the help hold state. The keymap and the shader are plain
functions.
"""

from dataclasses import dataclass, replace
from typing import Literal

from tea import Cmd, Data, Msg, Program

STEP_MS = 16  # one frame at about 60 Hz

type Command = Literal["toggle", "resume", "step", "help"]
type Bindings = dict[str, tuple[Command, str]]  # key -> (command, help text)

BINDINGS: Bindings = {
    " ": ("toggle", "pause or run"),
    "r": ("resume", "run"),
    ".": ("step", "one frame on, paused"),
    "?": ("help", "this help"),
}


def keydown(key: str) -> Msg:
    """The message a key-down arrives as."""
    return Msg("/keydown", key)


# TODO: group each part's functions (`clock_*`, `help_*`) into one structure a
# type checker checks, as `Program` groups a program's.


# 1. The keymap: a raw key-down becomes a command, or nothing.
def keymap(bindings: Bindings, msg: Msg) -> Command | None:
    match msg:
        case Msg("/keydown", str(key)) if key in bindings:
            return bindings[key][0]
        case _:
            return None


# 2. The pausable clock: the only part that knows about pausing.
@dataclass(frozen=True)
class Clock:
    origin: int  # the world's reading at which this clock reads zero
    frozen: int | None  # None while running; else the world's reading it stopped at


def clock_update(clock: Clock, command: Command, now: int) -> Clock:
    match command, clock.frozen:
        case "toggle", None:
            return replace(clock, frozen=now)
        case ("toggle" | "resume"), int(frozen):
            return Clock(origin=clock.origin + now - frozen, frozen=None)
        case "step", frozen:
            return replace(clock, frozen=(now if frozen is None else frozen) + STEP_MS)
        case _:
            return clock


def clock_time(clock: Clock, now: int) -> int:
    return (now if clock.frozen is None else clock.frozen) - clock.origin


# 3. The shader: it is given a time, and has never heard of pausing.
def shader_view(time: int) -> Data:
    return {"time": time}


# 4. The help: open or closed, and its lines come from the keybinds.
def help_update(is_open: bool, command: Command) -> bool:
    return not is_open if command == "help" else is_open


def help_view(is_open: bool, bindings: Bindings) -> Data:
    if not is_open:
        return None
    return [
        f"{'Space' if key == ' ' else key}  {text}"
        for key, (_, text) in bindings.items()
    ]


# The wiring, by hand: this is the whole outer program.
@dataclass(frozen=True)
class State:
    clock: Clock
    help_open: bool


def now(level: Data) -> int:
    """The clock reading in a level-input `{"now": n}`, in whole milliseconds."""
    match level:
        case {"now": int(n)}:
            return n
        case _:
            raise AssertionError(level)


def update(state: State, msg: Msg, level: Data) -> tuple[State, list[Cmd]]:
    command = keymap(BINDINGS, msg)
    if command is None:
        return state, []
    clock = clock_update(state.clock, command, now(level))
    return State(clock, help_update(state.help_open, command)), []


def subscriptions(state: State, level: Data) -> Data:
    """Where messages come from, and how often `view` is re-read.

    "keydown": always, the source of `/keydown` messages. "frames": while the
    clock runs, re-read `view` at the display's rate; it sends no message.
    """
    if state.clock.frozen is None:
        return ["keydown", "frames"]
    else:
        return ["keydown"]


def view(state: State, level: Data) -> Data:
    return {
        "shader": shader_view(clock_time(state.clock, now(level))),
        "help": help_view(state.help_open, BINDINGS),
    }


PROGRAM = Program(
    init=(State(Clock(origin=0, frozen=0), help_open=False), []),  # paused at zero
    update=update,
    subscriptions=subscriptions,
    view=view,
)
