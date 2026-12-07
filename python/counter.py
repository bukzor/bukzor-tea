"""The counter of the Elm guide's "Buttons": a count, and a button either side
of it, one to decrement it and one to increment it.
"""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import override

from tea import tea


@dataclass(frozen=True)
class Increment:
    """The "+" button was clicked."""


@dataclass(frozen=True)
class Decrement:
    """The "-" button was clicked."""


type Message = Increment | Decrement


@dataclass(frozen=True)
class Button:
    """A button labelled `label`: a click on it gives `clicked`."""

    label: str
    clicked: Message


@dataclass(frozen=True)
class Counter(tea.Machine[int, Message, tuple[Button, int, Button]]):
    @override
    def init(self) -> int:
        return 0

    @override
    def update(self, count: int, message: Message) -> tea.Next[int]:
        match message:
            case Increment():
                return count + 1, ()
            case Decrement():
                return count - 1, ()

    @override
    def subscriptions(self, count: int) -> Sequence[tea.Each[Message]]:
        return (tea.Each(Increment), tea.Each(Decrement))

    @override
    def view(self, count: int) -> tuple[Button, int, Button]:
        return (Button("-", Decrement()), count, Button("+", Increment()))
