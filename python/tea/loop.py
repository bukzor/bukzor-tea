"""The loop's `step`, and what it gives: `spec/README.md`, "The loop". The loop's
state is the program's. The pump, its impure caller, is in `pump.py`.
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


def matched[Message](
    event: object, subscriptions: Sequence[Subscription[Message]]
) -> Message | None:
    """`event`, as the first of `subscriptions` that matches it gives it; None
    if none matches it.
    """
    return next((m for s in subscriptions if (m := s.match(event)) is not None), None)


def step[State, Message, View, Caused = Never](
    program: Machine[State, Message, View, Caused],
    state: State,
    event: object,
) -> tuple[State, Output[Message, View, Caused]]:
    """One call of the loop: an event in, one output out.

    The program is given an event only while a subscription it holds matches it,
    as that subscription's match.

    Deterministic: it reads no clock, performs nothing and draws nothing.
    """
    if (message := matched(event, program.subscriptions(state))) is not None:
        state, caused = program.update(state, message)
    else:
        caused = ()  # dropped: the program does not hold it
    return state, Output(caused, program.subscriptions(state), program.view(state))
