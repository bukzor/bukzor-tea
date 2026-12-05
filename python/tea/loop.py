"""The loop's `step`, and what it takes and gives: `spec/README.md`, "The loop",
in its order. The pump, its impure caller, is in `pump.py`.
"""

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from typing import Never, NewType

from .machine import Machine, Request
from .sources import sources
from .wire import Data, Kind, decode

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
class Sent[Command: sources.Command[object], Message]:
    """One sending of a request: the request, and its number."""

    number: RequestNumber
    request: Request[Command, Message]


@dataclass(frozen=True)
class Output[Command: sources.Command[object], Message, View]:
    sent: Sequence[Sent[Command, Message]]
    subscriptions: Sequence[sources.Subscription[Message]]
    view: View


@dataclass(frozen=True)
class LoopState[State, Message]:
    program_state: State
    requests_sent: int
    # By number, the kind each response still owed comes back as.
    responses_owed: Mapping[RequestNumber, Kind[Message]]


def step[State, Message, Level, View, Command: sources.Command[object] = Never](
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
