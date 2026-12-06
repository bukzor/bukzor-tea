"""The loop's `step`, and what it gives: `spec/README.md`, "The loop". The loop's
state is the program's. The pump, its impure caller, is in `pump.py`.
"""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Never, final

from .machine import Machine, Subscription


@final
class Unstarted:
    """What the loop holds before its first call, which starts the program. Not
    None, which may be a program's state.
    """


UNSTARTED = Unstarted()


@dataclass(frozen=True)
class Output[Message, Caused, View]:
    caused: Sequence[Caused]
    subscriptions: Sequence[Subscription[Message]]
    view: View


def held[Message](
    event: object, subscriptions: Sequence[Subscription[Message]]
) -> Message | None:
    """`event`, as the first of `subscriptions` that matches it gives it; None
    if none matches it.
    """
    return next((m for s in subscriptions if (m := s.match(event)) is not None), None)


def step[State, Message, View, Caused = Never](
    program: Machine[State, Message, View, Caused],
    state: State | Unstarted,
    event: object | None,
) -> tuple[State, Output[Message, Caused, View]]:
    """One call of the loop: an event in, or None to start the program; one
    output out. `state` is `UNSTARTED` before the first call, which starts the
    program.

    The program is given an event only while a subscription it holds matches it,
    as that subscription's match.

    Deterministic: it reads no clock, performs nothing and draws nothing.
    """
    if isinstance(state, Unstarted):
        assert event is None, event
        state, caused = program.init()
    elif (message := held(event, program.subscriptions(state))) is not None:
        state, caused = program.update(state, message)
    else:
        assert event is not None, state
        caused = ()  # dropped: the program does not hold it
    return state, Output(caused, program.subscriptions(state), program.view(state))
