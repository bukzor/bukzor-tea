"""A machine, the one shape of a program and of its stateful parts, and the
request a program sends: `spec/README.md`, "A program".
"""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Never, Protocol

from .sources import sources
from .wire import Kind


@dataclass(frozen=True)
class Request[Command: sources.Command[object], Message]:
    """An edge-output: a command, sent once, for the host or the program's
    interpreter to answer once.

    Given `response_as`, a kind, the outcome comes back later as a message of
    that kind, carrying it. `None`: no outcome is wanted.
    """

    command: Command
    response_as: Kind[Message] | None = None


type Next[State, EdgeOutput = Never] = tuple[State, Sequence[EdgeOutput]]
"""What `init` and `update` give: the next state, and the edge-outputs sent."""


# TODO(owner, 2026-12-04): if we really want it (and we should determine that
# after more usage), an "ergonomics layer" that lets us write a Machine without
# outputs in a shorthand, but the runtime can use it as a standard Machine
# without special casing. "No, not now, maybe never."
class Machine[State, EdgeInput, LevelInput, View, EdgeOutput = Never](Protocol):
    """A state, with an edge-input (an occurrence: it happened once) and a
    level-input (a sample: a value that always exists), told apart. It answers
    each edge-input with edge-outputs. It has two level-outputs: its view, for
    whoever reads it, and its subscriptions, its demand on its inputs, for
    whoever supplies them.

    Its functions are pure and total, and each is given the level-input sampled
    once for that call.

    Machines compose: a machine wired by hand inside another hands its parent
    its subscriptions, and the parent's own contain each of them, translated to
    the parent's messages, except those the parent meets itself.
    """

    def init(self, level: LevelInput, /) -> Next[State, EdgeOutput]: ...

    def update(
        self, state: State, edge: EdgeInput, level: LevelInput, /
    ) -> Next[State, EdgeOutput]: ...

    def view(self, state: State, level: LevelInput, /) -> View: ...

    def subscriptions(
        self, state: State, level: LevelInput, /
    ) -> Sequence[sources.Subscription[EdgeInput]]: ...
