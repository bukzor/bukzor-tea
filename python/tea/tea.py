"""A TEA program and its loop, as `spec/README.md` states them, in its order.

Data, and the encoding between it and typed values, are in `wire.py`. The pump,
the impure caller of `step`, is in `pump.py`. What a subscription names, a
source of messages, is in `sources/`.
"""

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from typing import Never, NewType, Protocol

from .sources.sources import Subscription
from .wire import Data, Kind, decode

# ## A program


@dataclass(frozen=True)
class Request[Command, Message]:
    """An edge-output: a command for an interpreter outside the program.

    Given `response_as`, a kind, the outcome comes back later as a message of
    that kind, carrying it. `None`: no outcome is wanted.
    """

    command: Command
    response_as: Kind[Message] | None = None


type Next[State, EdgeOutput = Never] = tuple[State, Sequence[EdgeOutput]]
"""What `init` and `update` give: the next state, and the edge-outputs sent."""


# TODO(owner, 2026-12-04): if we really want it (and we should determine that
# after more usage), an "ergonomics layer" that lets us write a Machine without
# outputs in a shorthand, but the runtime can use it as a standard Machine
# without special casing. "No, not now, maybe never."
class Machine[State, EdgeInput, LevelInput, View, EdgeOutput = Never](Protocol):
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

    def init(self, level: LevelInput, /) -> Next[State, EdgeOutput]: ...

    def update(
        self, state: State, edge: EdgeInput, level: LevelInput, /
    ) -> Next[State, EdgeOutput]: ...

    def view(self, state: State, level: LevelInput, /) -> View: ...

    def subscriptions(
        self, state: State, level: LevelInput, /
    ) -> Sequence[Subscription[EdgeInput]]: ...


# ## The loop

RequestNumber = NewType("RequestNumber", int)  # its place in the order sent, from 0


@dataclass(frozen=True)
class Response:
    """The outcome of the request sent with this number, as the interpreter gave
    it.
    """

    number: RequestNumber
    outcome: Data


type Arrival[Message] = Message | Response
"""What enters the loop: a message from a subscription's source, or a response."""


@dataclass(frozen=True)
class Refresh:
    """No arrival: re-read the level-outputs, at this call's level-input."""


@dataclass(frozen=True)
class Sent[Command, Message]:
    """One sending of a request: the request, and its number."""

    number: RequestNumber
    request: Request[Command, Message]


@dataclass(frozen=True)
class Output[Command, Message, View]:
    sent: Sequence[Sent[Command, Message]]
    subscriptions: Sequence[Subscription[Message]]
    view: View


@dataclass(frozen=True)
class LoopState[State, Message]:
    program_state: State
    requests_sent: int
    # By number, the kind each response still owed comes back as.
    responses_owed: Mapping[RequestNumber, Kind[Message]]


def step[State, Message, Level, View, Command = Never](
    program: Machine[State, Message, Level, View, Request[Command, Message]],
    loop_state: LoopState[State, Message] | None,
    arrival: Arrival[Message] | Refresh,
    level: Level,
) -> tuple[LoopState[State, Message], Output[Command, Message, View]]:
    """One call of the loop: an arrival or a refresh, and the level-input, in; one
    output out. `loop_state` is None before the first call, which starts the
    program.

    A program is a machine whose edge-outputs are requests; its edge-inputs are
    its messages, and its subscriptions' audience is the runtime. Every source of
    messages is named by an output: a subscription for an outside source, a
    request's `response_as` for an outcome.

    Deterministic: it reads no clock, performs no command and draws nothing.
    """
    # 0. Start. `init` is given the first call's level-input; its requests
    # leave ahead of that call's own.
    if loop_state is None:
        program_state, from_init = program.init(level)
        loop_state = LoopState(program_state, requests_sent=0, responses_owed={})
    else:
        from_init = ()
    responses_owed = dict(loop_state.responses_owed)

    # 1. Resolve. The arrival becomes at most one message.
    match arrival:
        case Refresh():
            msg = None
        case Response(number, outcome) if number in responses_owed:
            msg = decode(responses_owed.pop(number), outcome)
        case Response():
            msg = None  # dropped: no request still owed a response has this number
        case _:
            msg = arrival

    # 2. Update.
    if msg is None:
        program_state, requests = loop_state.program_state, ()
    else:
        program_state, requests = program.update(loop_state.program_state, msg, level)

    # 3. Send.
    requests_sent = loop_state.requests_sent
    sent: list[Sent[Command, Message]] = []
    for request in [*from_init, *requests]:
        number = RequestNumber(requests_sent)
        if request.response_as is not None:
            responses_owed[number] = request.response_as
        sent.append(Sent(number, request))
        requests_sent += 1

    # 4. View.
    output = Output(
        sent,
        subscriptions=program.subscriptions(program_state, level),
        view=program.view(program_state, level),
    )
    return LoopState(program_state, requests_sent, responses_owed), output
