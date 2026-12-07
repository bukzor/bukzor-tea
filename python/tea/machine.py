"""The two kinds of machine, and what their events and subscriptions are.

A tea machine, `Machine`, is the one shape of a program and of its stateful
parts: `spec/README.md`, "A program". A mealy machine, `Mealy`, is what a
subscription is: a state and a step, with no view and no subscriptions.

An event is a frozen dataclass instance. A program holds subscriptions; a
subscription names sources; a source names nothing.
"""

from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from typing import Never, Protocol, override

type Next[State, Caused = Never] = tuple[State, Sequence[Caused]]
"""What `update` gives: the next state, and the events it causes."""

type Source = type[object]
"""A class of events a host can give. An event of a source is an instance of
it, in no place or in places at any depth (`par.py`).
"""


class Mealy[Message](Protocol):
    """A mealy machine over events, at one of its states. At each event it steps
    to its next state, and gives its holder messages. Its step is pure and
    total, as a tea machine's functions are.
    """

    def step(self, event: object, /) -> tuple[Mealy[Message], Sequence[Message]]:
        """The machine at its next state, and what its holder is given."""
        ...


class Subscription[Message](Mealy[Message], Protocol):
    """What its holder is given, each a `Message`: what its mealy machine gives,
    from its first state, stepped at every event the pump takes while it is
    held.
    """

    @property
    def sources(self) -> Sequence[Source]:
        """What it asks its host to give it: the pump causes `Hold` of the
        sources the held subscriptions name. At an event of none of them, its
        machine gives nothing and keeps its state.
        """
        ...


@dataclass(frozen=True)
class Each[Message](Subscription[Message]):
    """Each event of the class `source`: the identity over that source."""

    source: type[Message]

    @property
    @override
    def sources(self) -> Sequence[Source]:
        return (self.source,)

    @override
    def step(self, event: object) -> tuple[Each[Message], Sequence[Message]]:
        return self, (event,) if isinstance(event, self.source) else ()


def sources_of(subscriptions: Iterable[Subscription[object]]) -> tuple[Source, ...]:
    """The sources `subscriptions` name, each once, in order."""
    return tuple(dict.fromkeys(src for s in subscriptions for src in s.sources))


# TODO(owner, 2026-12-04): if we really want it (and we should determine that
# after more usage), an "ergonomics layer" that lets us write a Machine without
# outputs in a shorthand, but the runtime can use it as a standard Machine
# without special casing. "No, not now, maybe never."
class Machine[State, Message, View, Caused = Never](Protocol):
    """A tea machine: a state, changed only by its messages, which are what it
    is handed: a program, the events its subscriptions give it; a part, what
    its parent hands it. It begins at its first state, having caused nothing;
    at each message it may cause events. Its view, for whoever reads it, and
    its subscriptions, which give it the events it holds, are functions of its
    state.

    Its functions are pure, and total on what each supports. A bound its types
    cannot carry, a function asserts: handed anything else, it raises
    `AssertionError`.

    Machines compose. `Par` puts two side by side, as one (`par.py`). A
    machine wired by hand inside another hands its parent its subscriptions,
    and the parent's own contain each of them; it is given whatever its parent
    hands it, which may be more than it holds.
    """

    def init(self) -> State: ...

    def update(self, state: State, message: Message, /) -> Next[State, Caused]: ...

    def view(self, state: State, /) -> View: ...

    def subscriptions(self, state: State, /) -> Sequence[Subscription[Message]]: ...
