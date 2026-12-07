"""The loop's `step`, and what it gives: `spec/README.md`, "The loop". The loop's
state is the program's. Which messages a program is given is the pump's, its
impure caller, in `pump.py`.
"""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Never

from .machine import Machine, Subscription


@dataclass(frozen=True)
class Output[Message, View, Caused]:
    caused: Sequence[Caused]
    subscriptions: Sequence[Subscription[Message]]
    view: View


def step[State, Message, View, Caused = Never](
    program: Machine[State, Message, View, Caused],
    state: State,
    message: Message,
) -> tuple[State, Output[Message, View, Caused]]:
    """One call of the loop: a message in, one output out.

    Deterministic: it reads no clock, performs nothing and draws nothing.
    """
    state, caused = program.update(state, message)
    return state, Output(caused, program.subscriptions(state), program.view(state))
