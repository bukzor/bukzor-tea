"""A machine, the one shape of a program and of its stateful parts:
`spec/README.md`, "A program".
"""

from collections.abc import Sequence
from typing import Never, Protocol, TypeIs

from . import host

type Next[State, Command = Never] = tuple[State, Sequence[Command]]
"""What `init` and `update` give: the next state, and the commands sent."""


# TODO(owner, 2026-12-04): if we really want it (and we should determine that
# after more usage), an "ergonomics layer" that lets us write a Machine without
# outputs in a shorthand, but the runtime can use it as a standard Machine
# without special casing. "No, not now, maybe never."
class Machine[State, Message, View, Command = Never](Protocol):
    """A state, changed only by its messages, each an occurrence: it happened
    once. It answers each message with commands. Its view, for whoever reads it,
    and its subscriptions, its demand on its sources, are functions of its state.

    Its functions are pure and total.

    Machines compose: a machine wired by hand inside another hands its parent
    its subscriptions, and the parent's own contain each of them. An event names
    its subscription, so the parent can tell whose it is.
    """

    def init(self) -> Next[State, Command]: ...

    def update(self, state: State, message: Message, /) -> Next[State, Command]: ...

    def view(self, state: State, /) -> View: ...

    def subscriptions(self, state: State, /) -> Sequence[host.Subscription[object]]: ...


def is_message_by_assumption[State, Message, View, Command](
    msg: object, _program: Machine[State, Message, View, Command]
) -> TypeIs[Message]:
    """`msg` is one of `program`'s messages, assumed, not checked. A program's
    messages include the events of each subscription and the reply to each
    command it names: a rule no type the checker reads can state.
    """
    return isinstance(msg, host.Event | host.Reply)
