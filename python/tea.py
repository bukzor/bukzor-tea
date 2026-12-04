"""A TEA program and its loop, as `spec/README.md` states them, in its order.

Data, and the encoding between it and typed values, are in `wire.py`. The pump,
the impure caller of `step`, is in `pump.py`.
"""

from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from typing import Never, NewType, Protocol

from wire import Data, decode

# ## A program

type Kind[M] = Callable[..., M]
"""A kind of message: a frozen dataclass of at most one field, whose value it
carries. Its name, as a string, exists only on the wire.
"""


@dataclass(frozen=True)
class Cmd[Request, Message]:
    """An edge-output: a request for an interpreter outside the program.

    Given a `reply` kind, the outcome comes back later as a message of that kind,
    carrying it. `None`: no outcome is wanted.
    """

    request: Request
    reply: Kind[Message] | None = None


# Subscriptions: what a program wants kept running, as the runtime offers it.
# Each source of messages names the kind its messages arrive as.


@dataclass(frozen=True)
class Frames:
    """Re-read the views at the display's rate. Its source sends no message."""


Key = NewType("Key", str)  # a key's name, as the host reports it: " ", "r"


@dataclass(frozen=True)
class KeyDowns[Message]:
    """Each key-down, as `send(key)`."""

    send: Callable[[Key], Message]


@dataclass(frozen=True)
class Inbox[Message]:
    """Messages of the kind `send`, from whatever outside source the host wires
    to it.
    """

    send: Kind[Message]


type Subscription[Message] = Frames | KeyDowns[Message] | Inbox[Message]


type Next[State, Out = Never] = tuple[State, Sequence[Out]]
"""What `init` and `update` give: the next state, and the edge-outputs sent."""


# TODO(owner, 2026-12-04): if we really want it (and we should determine that
# after more usage), an "ergonomics layer" that lets us write a Machine without
# outputs in a shorthand, but the runtime can use it as a standard Machine
# without special casing. "No, not not, maybe never."
class Machine[State, Edge, Level, View, Out = Never](Protocol):
    """A state, with an edge-input (an occurrence: it happened once) and a
    level-input (a sample: a value that always exists), told apart. It answers
    each edge-input with edge-outputs. It has two level-outputs: its view, for
    whoever reads it, and its subscriptions, its demand on its inputs, for
    whoever supplies them.

    Its functions are pure and total, and each is given the level-input sampled
    once for that call.

    Machines compose: a machine wired by hand inside another hands its parent
    its subscriptions, and the parent's own contain each of them, translated to
    the parent's messages, except those the parent meets itself.
    """

    def init(self, level: Level, /) -> Next[State, Out]: ...

    def update(self, state: State, edge: Edge, level: Level, /) -> Next[State, Out]: ...

    def view(self, state: State, level: Level, /) -> View: ...

    def subscriptions(
        self, state: State, level: Level, /
    ) -> Sequence[Subscription[Edge]]: ...


class Program[State, Message, Level, View, Request = Never](
    Machine[State, Message, Level, View, Cmd[Request, Message]], Protocol
):
    """The four parts of TEA: a machine whose edge-inputs are its messages and
    whose edge-outputs are commands. Its subscriptions' audience is the runtime.

    Every source of messages is named by an output: a subscription for an
    outside source, a command's `reply` for an outcome.
    """


# ## The loop


@dataclass(frozen=True)
class Dispatch[Message]:
    """A message from outside: from a subscription's source."""

    msg: Message


@dataclass(frozen=True)
class Reply:
    """The outcome of the command that left with this tag, as the interpreter
    gave it.
    """

    tag: int
    value: Data


type Arrival[Message] = Dispatch[Message] | Reply


@dataclass(frozen=True)
class Sample:
    """No arrival: the level-outputs, read at this call's level-input."""


@dataclass(frozen=True)
class Sent[Request, Message]:
    """A command as it leaves the loop."""

    tag: int
    reply: Kind[Message] | None
    request: Request


@dataclass(frozen=True)
class Output[Request, Message, View]:
    edge_out: Sequence[Sent[Request, Message]]
    subscriptions: Sequence[Subscription[Message]]
    view: View


@dataclass(frozen=True)
class Loop[State, Message]:
    state: State
    next_tag: int  # how many commands have been sent
    pending: Mapping[int, Kind[Message]]  # tag -> reply kind, per command owed one


def step[State, Message, Level, View, Request](
    program: Program[State, Message, Level, View, Request],
    loop: Loop[State, Message] | None,
    arrival: Arrival[Message] | Sample,
    level: Level,
) -> tuple[Loop[State, Message], Output[Request, Message, View]]:
    """One call of the loop: an arrival or a sample, and the level-input, in; one
    output out. `loop` is None before the first call, which starts the program.

    Deterministic: it reads no clock, performs no command and draws nothing.
    """
    # 0. Start. `init` is given the first call's level-input; its commands
    # leave ahead of that call's own.
    if loop is None:
        state, sent_first = program.init(level)
        loop = Loop(state, next_tag=0, pending={})
    else:
        sent_first = ()
    pending = dict(loop.pending)

    # 1. Resolve. The arrival becomes at most one message.
    match arrival:
        case Sample():
            msg = None
        case Dispatch():
            msg = arrival.msg
        case Reply(tag, value) if tag in pending:
            msg = decode(pending.pop(tag), value)
        case Reply():
            msg = None  # dropped: no command still owed an outcome has this tag

    # 2. Update.
    if msg is None:
        state, cmds = loop.state, ()
    else:
        state, cmds = program.update(loop.state, msg, level)

    # 3. Send.
    next_tag = loop.next_tag
    edge_out: list[Sent[Request, Message]] = []
    for cmd in [*sent_first, *cmds]:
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
    return Loop(state, next_tag=next_tag, pending=pending), output
