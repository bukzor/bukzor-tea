"""The loop's `step`, and what it gives: `spec/README.md`, "The loop". The loop's
state is the program's. The pump, its impure caller, is in `pump.py`.
"""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Never, final

from . import host
from .machine import Machine, is_message_by_assumption


@final
class Unstarted:
    """What the loop holds before its first call, which starts the program. Not
    None, which may be a program's state.
    """


UNSTARTED = Unstarted()


@dataclass(frozen=True)
class Output[Command: host.Command, View]:
    commands: Sequence[Command]
    subscriptions: Sequence[host.Subscription[object]]
    view: View


def step[State, Message, View, Command: host.Command = Never](
    program: Machine[State, Message, View, Command],
    state: State | Unstarted,
    event: host.Event | None,
) -> tuple[State, Output[Command, View]]:
    """One call of the loop: an event in, or None to start the program; one
    output out. `state` is `UNSTARTED` before the first call, which starts the
    program.

    A program is a machine whose messages are the events of its subscriptions. It
    is given an event only while it holds the event's subscription.

    Deterministic: it reads no clock, performs no command and draws nothing.
    """
    if isinstance(state, Unstarted):
        assert event is None, event
        state, commands = program.init()
    else:
        assert event is not None, state
        subscription, value = event.subscription, event.value
        assert host.is_of(value, host.value_type(subscription)), event
        if subscription in program.subscriptions(state):
            assert is_message_by_assumption(event, program), event
            state, commands = program.update(state, event)
        else:
            commands = ()  # dropped: the program no longer holds its subscription
    return state, Output(commands, program.subscriptions(state), program.view(state))
