"""The loop's `step`, and what it gives: `spec/README.md`, "The loop". The loop's
state is the program's. The pump, its impure caller, is in `pump.py`.
"""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Never, final

from .host import is_held
from .machine import Machine


@final
class Unstarted:
    """What the loop holds before its first call, which starts the program. Not
    None, which may be a program's state.
    """


UNSTARTED = Unstarted()


@dataclass(frozen=True)
class Output[Caused, View]:
    caused: Sequence[Caused]
    subscriptions: Sequence[type[object]]
    view: View


def step[State, Message, View, Caused = Never](
    program: Machine[State, Message, View, Caused],
    state: State | Unstarted,
    event: object | None,
) -> tuple[State, Output[Caused, View]]:
    """One call of the loop: an event in, or None to start the program; one
    output out. `state` is `UNSTARTED` before the first call, which starts the
    program.

    The program is given an event only while it holds the event's class.

    Deterministic: it reads no clock, causes nothing and draws nothing.
    """
    if isinstance(state, Unstarted):
        assert event is None, event
        state, caused = program.init()
    elif is_held(event, program.subscriptions(state)):
        state, caused = program.update(state, event)
    else:
        assert event is not None, state
        caused = ()  # dropped: the program does not hold its class
    return state, Output(caused, program.subscriptions(state), program.view(state))
