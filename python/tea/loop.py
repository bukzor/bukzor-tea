"""The loop's `step`, and what it takes and gives: `spec/README.md`, "The loop",
in its order. The pump, its impure caller, is in `pump.py`.
"""

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from typing import Never, NewType, TypeIs

from . import host
from .host import Data
from .machine import Machine

CommandNumber = NewType("CommandNumber", int)  # its place in the order sent, from 0


@dataclass(frozen=True)
class Response:
    """The outcome of the command sent with this number, as the host gave it."""

    number: CommandNumber
    outcome: Data


type Arrival = host.Event[host.Subscription[object], Data] | Response
"""What the host gives the loop: an event from a subscription's source, or a
response. With a `Refresh`, which gives nothing, it is the loop's edge-input.
"""


@dataclass(frozen=True)
class Refresh:
    """No arrival: re-read the level-outputs, at this call's level-input."""


@dataclass(frozen=True)
class Sent[Command: host.Command[object]]:
    """One sending of a command: its number, and the command."""

    number: CommandNumber
    command: Command


@dataclass(frozen=True)
class Output[Command: host.Command[object], View]:
    sent: Sequence[Sent[Command]]
    subscriptions: Sequence[host.Subscription[object]]
    view: View


@dataclass(frozen=True)
class LoopState[State, Command: host.Command[object]]:
    program_state: State
    next_number: CommandNumber
    unanswered: Mapping[CommandNumber, Command]


def step[State, Message, LevelInput, View, Command: host.Command[object] = Never](
    program: Machine[State, Message, LevelInput, View, Command],
    loop_state: LoopState[State, Command] | None,
    edge_in: Arrival | Refresh,
    level: LevelInput,
) -> tuple[LoopState[State, Command], Output[Command, View]]:
    """One call of the loop: an edge-input and the level-input in; one output out.
    `loop_state` is None before the first call, which starts the program.

    A program is a machine whose edge-outputs are commands; its edge-inputs are
    its messages. Each message names the output it comes from: an event its
    subscription, a reply its command.

    Deterministic: it reads no clock, performs no command and draws nothing.
    """

    def is_message_by_assumption(msg: object) -> TypeIs[Message]:
        """A program's messages include the events of each subscription and the
        reply to each command it names: a rule no type the checker reads can
        state, so here it is assumed, not checked.
        """
        return isinstance(msg, host.Event | host.Reply)

    # 0. Start. `init` is given the first call's level-input; its commands
    # leave ahead of that call's own.
    if loop_state is None:
        program_state, from_init = program.init(level)
        loop_state = LoopState(program_state, CommandNumber(0), unanswered={})
    else:
        from_init = ()
    unanswered = dict(loop_state.unanswered)

    # 1. Resolve. The edge-input becomes at most one message.
    match edge_in:
        case Refresh():
            msg = None
        case Response(number, outcome) if number in unanswered:
            command = unanswered.pop(number)
            assert host.gives(command, outcome), (command, outcome)
            msg = host.Reply(command, outcome)
        case Response():
            msg = None  # dropped: no command still unanswered has this number
        case host.Event(subscription, value):
            assert host.gives(subscription, value), edge_in
            msg = edge_in

    # 2. Update.
    if msg is None:
        program_state, commands = loop_state.program_state, ()
    else:
        assert is_message_by_assumption(msg), msg
        program_state, commands = program.update(loop_state.program_state, msg, level)

    # 3. Send. Each command is numbered in the order sent, and is unanswered.
    sent = [
        Sent(CommandNumber(loop_state.next_number + i), command)
        for i, command in enumerate([*from_init, *commands])
    ]
    unanswered.update({s.number: s.command for s in sent})

    # 4. View.
    output = Output(
        sent,
        subscriptions=program.subscriptions(program_state, level),
        view=program.view(program_state, level),
    )
    next_number = CommandNumber(loop_state.next_number + len(sent))
    return LoopState(program_state, next_number, unanswered), output
