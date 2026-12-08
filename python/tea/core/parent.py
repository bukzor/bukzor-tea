"""A parent: a tea machine that holds a row of parts behind messages of its own.
Its author says what it hands its parts of each of its own messages, what it
holds of its own, and what it shows of its parts' views; the parent keeps the
rest: it holds what its parts hold, hands each what that gives, and joins what
they cause.
"""

from collections.abc import Sequence
from typing import Never, Protocol, TypeIs, final, override

from .machine import Machine, Next, Placed, Subscription


class Parent[State, Own, PartMessage: Placed[int, object], Views, View, Caused = Never](
    Machine[State, Own | PartMessage, View, Placed[int, Caused]], Protocol
):
    """`parts`, behind messages of its own. Its state is theirs. Each of its own
    messages it hands its parts as the messages `handed` gives, in order, and
    causes what they cause, `Caused` in their places; each placed message, what
    its parts' subscriptions give, it hands them as it is. It holds its own
    subscriptions, then what its parts hold. It shows `view_of` its parts'
    views.

    Tentative: it has one user, the canvas, and a second parent that it serves,
    or fails to, settles it.

    Its own messages are in no place, and nothing checks it: a placed one is
    handed to the parts, never to `handed`. The run gives `update` a message
    alone, so only a place tells the two apart, and no type says "not placed".
    """

    @property
    def parts(self) -> Machine[State, PartMessage, Views, Placed[int, Caused]]: ...

    def handed(self, message: Own, /) -> Sequence[PartMessage]:
        """What its parts are handed of `message`, each in a part's place."""
        ...

    def own_subscriptions(self, state: State, /) -> Sequence[Subscription[Own]]: ...

    def view_of(self, views: Views, /) -> View: ...

    @final
    @override
    def init(self) -> State:
        return self.parts.init()

    @final
    @override
    def update(
        self, state: State, message: Own | PartMessage
    ) -> Next[State, Placed[int, Caused]]:
        if self._is_its_parts(message):
            return self.parts.update(state, message)
        elif self._is_its_own(message):
            caused: list[Placed[int, Caused]] = []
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

    @final
    @override
    def subscriptions(self, state: State) -> Sequence[Subscription[Own | PartMessage]]:
        return (*self.own_subscriptions(state), *self.parts.subscriptions(state))

    @final
    @override
    def view(self, state: State) -> View:
        return self.view_of(self.parts.view(state))
