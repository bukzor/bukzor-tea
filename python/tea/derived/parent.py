"""A parent of a row: a tea machine made of a row of parts, subscriptions of its
own and two functions of its author's, written with the core's public interface
alone. It adds no law: it is defined from its row.
"""

from collections.abc import Callable, Sequence
from dataclasses import KW_ONLY, dataclass
from typing import TypeIs, final, override

from ..core.core import Machine, Next, Placed, Subscription


@final
@dataclass(frozen=True)
class Parent[State, Own, PartMessage: Placed[int, object], Views, View, Caused](
    Machine[State, Own | PartMessage, View, Caused]
):
    """`parts`, behind messages of its own. It `holds` subscriptions of its own,
    then what its parts hold. Of each of its own messages, its parts are
    `handed` the placed messages `handed` gives, in order, and it causes what
    they cause; a placed message, what its parts' subscriptions give, its parts
    are handed as it is. It `shows` a function of its parts' views. Its state is
    theirs. Each type is said by the arguments it is made of.

    What it holds of its own is fixed, and neither function is given the
    parts' state: so it reads of its parts only what their four functions give,
    and parents of rows that no messages tell apart are not told apart (found
    by the kernel session, of a `holds` that was given the state).

    Tentative: it has one user, the canvas, and a second parent that it serves,
    or fails to, settles it.

    Its own messages are in no place, and nothing checks it: a placed one is
    handed to the parts, never to `handed`. The run gives `update` a message
    alone, so only a place tells the two apart, and no type says "not placed".
    """

    parts: Machine[State, PartMessage, Views, Caused]
    _: KW_ONLY
    holds: Sequence[Subscription[Own]]
    handed: Callable[[Own], Sequence[PartMessage]]
    shows: Callable[[Views], View]

    @override
    def init(self) -> State:
        return self.parts.init()

    @override
    def update(self, state: State, message: Own | PartMessage) -> Next[State, Caused]:
        if self._is_its_parts(message):
            return self.parts.update(state, message)
        elif self._is_its_own(message):
            caused: list[Caused] = []
            for handed in self.handed(message):
                state, more = self.parts.update(state, handed)
                caused += more
            return state, caused
        else:
            raise AssertionError(message)

    def _is_its_parts(self, message: Own | PartMessage) -> TypeIs[PartMessage]:
        return isinstance(message, Placed)

    def _is_its_own(self, message: Own | PartMessage) -> TypeIs[Own]:
        return not isinstance(message, Placed)

    @override
    def subscriptions(self, state: State) -> Sequence[Subscription[Own | PartMessage]]:
        return (*self.holds, *self.parts.subscriptions(state))

    @override
    def view(self, state: State) -> View:
        return self.shows(self.parts.view(state))
