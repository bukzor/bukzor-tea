"""The loop's `step`, and what it takes and gives: `spec/README.md`, "The loop",
in its order. The pump, its impure caller, is in `pump.py`.
"""

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from typing import Never, NewType, TypeIs

from .machine import Machine
from .sources import sources
from .wire import Data

CommandNumber = NewType("CommandNumber", int)  # its place in the order sent, from 0


@dataclass(frozen=True)
class Response:
    """The outcome of the command sent with this number, as the host gave it."""

    number: CommandNumber
    outcome: Data


type Arrival = sources.Event[sources.Subscription[object], Data] | Response
"""What enters the loop: an event from a subscription's source, or a response."""


@dataclass(frozen=True)
class Refresh:
    """No arrival: re-read the level-outputs, at this call's level-input."""


@dataclass(frozen=True)
class Sent[Command: sources.Command[object]]:
    """One sending of a command: its number, and the command."""

    number: CommandNumber
    command: Command


@dataclass(frozen=True)
class Output[Command: sources.Command[object], View]:
    sent: Sequence[Sent[Command]]
    subscriptions: Sequence[sources.Subscription[object]]
    view: View


@dataclass(frozen=True)
class LoopState[State, Command: sources.Command[object]]:
    program_state: State
    commands_sent: int
    unanswered: Mapping[CommandNumber, Command]


def step[State, Message, Level, View, Command: sources.Command[object] = Never](
    program: Machine[State, Message, Level, View, Command],
    loop_state: LoopState[State, Command] | None,
    arrival: Arrival | Refresh,
    level: Level,
) -> tuple[LoopState[State, Command], Output[Command, View]]:
    """One call of the loop: an arrival or a refresh, and the level-input, in; one
    output out. `loop_state` is None before the first call, which starts the
    program.

    A program is a machine whose edge-outputs are commands; its edge-inputs are
    its messages, and its subscriptions' audience is the runtime. Each message
    names the output it comes from: an event its subscription, a reply its
    command.

    Deterministic: it reads no clock, performs no command and draws nothing.
    """

    def is_message(msg: object) -> TypeIs[Message]:
        """A program's messages include the events of each subscription and the
        reply to each command it names: a rule no type the checker reads can
        state, so here it is assumed, not checked.
        """
        return isinstance(msg, sources.Event | sources.Reply)

    # 0. Start. `init` is given the first call's level-input; its commands
    # leave ahead of that call's own.
    if loop_state is None:
        program_state, from_init = program.init(level)
        loop_state = LoopState(program_state, commands_sent=0, unanswered={})
    else:
        from_init = ()
    unanswered = dict(loop_state.unanswered)

    # 1. Resolve. The arrival becomes at most one message.
    match arrival:
        case Refresh():
            msg = None
        case Response(number, outcome) if number in unanswered:
            command = unanswered.pop(number)
            assert sources.fits(command, outcome), (command, outcome)
            msg = sources.Reply(command, outcome)
        case Response():
            msg = None  # dropped: no command still unanswered has this number
        case sources.Event(subscription, value):
            assert sources.fits(subscription, value), arrival
            msg = arrival

    # 2. Update.
    if msg is None:
        program_state, commands = loop_state.program_state, ()
    else:
        assert is_message(msg), msg
        program_state, commands = program.update(loop_state.program_state, msg, level)

    # 3. Send. Each command is numbered in the order sent, and is unanswered.
    sent = [
        Sent(CommandNumber(loop_state.commands_sent + i), command)
        for i, command in enumerate([*from_init, *commands])
    ]
    unanswered.update({s.number: s.command for s in sent})

    # 4. View.
    output = Output(
        sent,
        subscriptions=program.subscriptions(program_state, level),
        view=program.view(program_state, level),
    )
    commands_sent = loop_state.commands_sent + len(sent)
    return LoopState(program_state, commands_sent, unanswered), output
