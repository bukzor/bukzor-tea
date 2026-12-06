"""A machine, the one shape of a program and of its stateful parts:
`spec/README.md`, "A program". And what its events and subscriptions are.

An event is a frozen dataclass instance. A subscription is a frozen dataclass
that matches events: `Each(Ask)` matches each `Ask`. A host serves `Each`; a
machine may also hold a derived subscription (`Sampled`), which a machine
around it serves.
"""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Never, Protocol, override

type Next[State, Caused = Never] = tuple[State, Sequence[Caused]]
"""What `init` and `update` give: the next state, and the events it causes."""


class Subscription[Message](Protocol):
    """Which events its holder is given, each as a `Message`."""

    def match(self, event: object, /) -> Message | None:
        """`event`, as a `Message`, if this matches it; else None."""
        ...


@dataclass(frozen=True)
class Each[Message](Subscription[Message]):
    """Each event of the class `source`."""

    source: type[Message]

    @override
    def match(self, event: object) -> Message | None:
        return event if isinstance(event, self.source) else None


def held[Message](
    event: object, subscriptions: Sequence[Subscription[Message]]
) -> Message | None:
    """`event`, as the first of `subscriptions` that matches it gives it; None
    if none matches it.
    """
    return next((m for s in subscriptions if (m := s.match(event)) is not None), None)


# TODO(owner, 2026-12-04): if we really want it (and we should determine that
# after more usage), an "ergonomics layer" that lets us write a Machine without
# outputs in a shorthand, but the runtime can use it as a standard Machine
# without special casing. "No, not now, maybe never."
class Machine[State, Message, View, Caused = Never](Protocol):
    """A state, changed only by its messages, each an event: it happened once. At
    each message it may cause events. Its view, for whoever reads it, and its
    subscriptions, which match the events it holds, are functions of its state.

    Its functions are pure and total.

    Machines compose: a machine wired by hand inside another hands its parent
    its subscriptions, and the parent's own contain each of them. It is given
    whatever its parent hands it, which may be more than it holds.
    """

    def init(self) -> Next[State, Caused]: ...

    def update(self, state: State, message: Message, /) -> Next[State, Caused]: ...

    def view(self, state: State, /) -> View: ...

    def subscriptions(self, state: State, /) -> Sequence[Subscription[Message]]: ...


# Not a base of `Machine`: a program written as a `Machine` would then hold, to
# the checker, any subscription, whatever its own `subscriptions` says.
class Holding[State, Message, View, Caused, Held: Subscription[object]](Protocol):
    """A machine whose subscriptions are each a `Held`."""

    def init(self) -> Next[State, Caused]: ...

    def update(self, state: State, message: Message, /) -> Next[State, Caused]: ...

    def view(self, state: State, /) -> View: ...

    def subscriptions(self, state: State, /) -> Sequence[Held]: ...


type Program[State, Message, View, Caused = Never] = Holding[
    State, Message, View, Caused, Each[Message]
]
"""A machine a host runs as it is: each subscription it holds is an `Each`, which
a host serves. One that holds a `Sampled` runs inside `Sampling`, which is one.
"""
