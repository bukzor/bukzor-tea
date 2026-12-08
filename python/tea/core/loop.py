"""The loop's `step`, and what it gives: `spec/README.md`, "The loop". The loop's
state is the program's. Which messages a program is given is the pump's, its
impure caller, in `tea/host/pump.py`.
"""

from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from typing import Generic, Never, TypeVar

from .machine import Machine, Subscription, is_value

Message = TypeVar("Message", covariant=True)
"""What an output's subscriptions give. Declared, as `machine.Value` is: so a
pump, which reads only their sources, takes an output of any program's messages.
"""
View = TypeVar("View")
Caused = TypeVar("Caused")


@dataclass(frozen=True)
class Output(Generic[Message, View, Caused]):  # noqa: UP046, see `Message`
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
        refuse_unless_values(self.subscriptions)


def refuse_unless_values(subscriptions: Iterable[Subscription[object]]) -> None:
    """Assert that each of `subscriptions` is a value (`is_value`)."""
    for subscription in subscriptions:
        assert is_value(subscription), (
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
