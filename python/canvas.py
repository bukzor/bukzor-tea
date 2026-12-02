"""The pausable shader canvas, as `spec/canvas/README.md` states it."""

from dataclasses import dataclass, replace

from tea import Cmd, Data, Msg, Program

STEP_MS = 16  # one frame at about 60 Hz


@dataclass(frozen=True)
class State:
    origin: int  # the clock reading at which the shader's time is zero
    frozen: int | None  # None while running; while paused, the reading shown
    help: bool  # whether the help overlay is open


def now(level: Data) -> int:
    """The clock reading in a level-input `{"now": n}`, in whole milliseconds."""
    match level:
        case {"now": int(n)}:
            return n
        case _:
            raise AssertionError(level)


def update(state: State, msg: Msg, level: Data) -> tuple[State, list[Cmd]]:
    match msg, state.frozen:
        case Msg("/key", "toggle"), None:
            return replace(state, frozen=now(level)), []
        case Msg("/key", "toggle" | "resume"), int(frozen):
            origin = state.origin + now(level) - frozen
            return replace(state, origin=origin, frozen=None), []
        case Msg("/key", "resume"), None:
            return state, []
        case Msg("/key", "step"), None:
            return replace(state, frozen=now(level) + STEP_MS), []
        case Msg("/key", "step"), int(frozen):
            return replace(state, frozen=frozen + STEP_MS), []
        case Msg("/key", "help"), _:
            return replace(state, help=not state.help), []
        case _:
            return state, []


def subscriptions(state: State, level: Data) -> Data:
    if state.frozen is None:
        return ["frames"]
    else:
        return []


def view(state: State, level: Data) -> Data:
    if state.frozen is None:
        return {"time": now(level) - state.origin, "help": state.help}
    else:
        return {"time": state.frozen - state.origin, "help": state.help}


PROGRAM = Program(
    init=(State(origin=0, frozen=0, help=False), []),
    update=update,
    subscriptions=subscriptions,
    view=view,
)
