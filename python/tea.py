"""A TEA program and its loop, as `spec/README.md` states them, in its order.

Each section below is the spec's section of the same name. The pump, the impure
caller of `step`, is in `pump.py`.
"""

from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass

# ## Data

type Data = None | bool | int | str | list[Data] | dict[str, Data]


def equal(a: Data, b: Data) -> bool:
    """The spec's equality of data, which is not Python's `==`.

    `True == 1` in Python, and here they differ: two data are equal only when
    they are the same kind of JSON value. Dicts compare in any key order.
    """
    match a, b:
        case list(), list():
            return len(a) == len(b) and all(map(equal, a, b))
        case dict(), dict():
            return a.keys() == b.keys() and all(equal(a[key], b[key]) for key in a)
        case _:
            return type(a) is type(b) and a == b


# ## A program


# TODO: a route is the name of a kind of message, and nothing more: no route
# here has two segments. A program should name its messages with something a
# type checker checks (a frozen dataclass per kind, say), with the string only
# on the wire. `Cmd.reply` names a kind of message too. When machines are
# nested by declaration, a path is a `tuple` of such names, added by the wiring.
@dataclass(frozen=True)
class Msg:
    """An edge-input: `value`, entering the program at `route`, such as "/key"."""

    route: str
    value: Data


@dataclass(frozen=True)
class Cmd:
    """An edge-output: a request for an interpreter outside the program.

    Given a `reply` route, the outcome comes back later as `Msg(reply, outcome)`.
    `None`: no outcome is wanted.
    """

    request: Data
    reply: str | None


# TODO: make `Program` an interface that a frozen dataclass implements, with
# `update`, `subscriptions` and `view` as methods and a program's constants
# (the canvas's keybinds) as fields. `init` then takes the level-input.
# TODO: a typing pass over this package: no bare `str` or `dict` where a
# checked type could stand (routes, subscriptions, the level-input, `Data`
# that a program narrows).
@dataclass(frozen=True)
class Program[State]:
    """The four parts of TEA. The last argument of each function is the
    level-input, such as the current time, sampled once for that call.

    The functions are pure and total. Given a message it does not accept,
    `update` returns its state and no commands.
    """

    init: tuple[State, Sequence[Cmd]]
    update: Callable[[State, Msg, Data], tuple[State, Sequence[Cmd]]]
    subscriptions: Callable[[State, Data], Data]
    view: Callable[[State, Data], Data]


# ## The loop


@dataclass(frozen=True)
class Dispatch:
    """A message from outside: a key adapter, a subscription's source."""

    msg: Msg


@dataclass(frozen=True)
class Reply:
    """The outcome of the command that left with this tag."""

    tag: int
    value: Data


type Arrival = Dispatch | Reply | None  # None: only the level-input is new


@dataclass(frozen=True)
class Sent:
    """A command as it leaves the loop."""

    tag: int
    reply: str | None
    request: Data


@dataclass(frozen=True)
class Output:
    edge_out: Sequence[Sent]
    subscriptions: Data
    view: Data


@dataclass(frozen=True)
class Loop[State]:
    state: State
    unsent: Sequence[Cmd]  # init's commands, until the first step sends them
    next_tag: int  # how many commands have been sent
    pending: Mapping[int, str]  # tag -> reply route, per command still owed one


def start[State](program: Program[State]) -> Loop[State]:
    """The loop before its first step. It calls nothing."""
    state, unsent = program.init
    return Loop(state, unsent, next_tag=0, pending={})


def step[State](
    program: Program[State], loop: Loop[State], arrival: Arrival, level: Data
) -> tuple[Loop[State], Output]:
    """One call of the loop: the arrival and the level-input in, one output out.

    Deterministic: it reads no clock, performs no command and draws nothing.
    """
    pending = dict(loop.pending)

    # 1. Resolve. The arrival becomes at most one message.
    match arrival:
        case None:
            msg = None
        case Dispatch():
            msg = arrival.msg
        case Reply(tag, value) if tag in pending:
            msg = Msg(pending.pop(tag), value)
        case Reply():
            msg = None  # dropped: no command still owed an outcome has this tag

    # 2. Update.
    if msg is None:
        state, cmds = loop.state, ()
    else:
        state, cmds = program.update(loop.state, msg, level)

    # 3. Send.
    next_tag = loop.next_tag
    edge_out: list[Sent] = []
    for cmd in [*loop.unsent, *cmds]:
        if cmd.reply is not None:
            pending[next_tag] = cmd.reply
        edge_out.append(Sent(next_tag, cmd.reply, cmd.request))
        next_tag += 1

    # 4. View.
    output = Output(
        edge_out,
        subscriptions=program.subscriptions(state, level),
        view=program.view(state, level),
    )
    return Loop(state, unsent=(), next_tag=next_tag, pending=pending), output
