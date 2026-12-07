"""The loop's `step`, and what it gives: `spec/README.md`, "The loop". The loop's
state is the program's. Which messages a program is given is the pump's, its
impure caller, in `pump.py`.
"""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Never

from .machine import Machine, Subscription, is_value


@dataclass(frozen=True)
class Output[Message, View, Caused]:
    """What one call gave: what it caused, and the subscriptions and view at
    the state it left. Each subscription is a value, as a frozen dataclass is:
    a run keys each machine by its subscription, so one compared by identity
    would start again at every call. Its class is the author's, which a type
    cannot hold to it, so it is asserted here, where every call's are given.
    """

    caused: Sequence[Caused]
    subscriptions: Sequence[Subscription[Message]]
    view: View

    def __post_init__(self) -> None:
        for subscription in self.subscriptions:
            assert is_value(subscription) and (
                type(subscription).__eq__ is not object.__eq__
            ), (
                f"{subscription!r} is no value: a subscription is compared by "
                "`==` and hashed, as a frozen dataclass is"
            )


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
