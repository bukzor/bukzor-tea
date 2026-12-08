"""Two tea machines side by side, as one: `MachinePair`. A part is told apart by its
place, first or second, and has no name. What it is given, causes, shows and
holds is placed; whoever performs a placed cause or shows a placed view gives
what follows it in the same place (`Placed.within`), so each part is given what
its own subscriptions give.
"""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import override

from .machine import Machine, Mealy, Next, Placed, Source, Subscription, Value


@dataclass(frozen=True)
class First(Placed[Value]):
    """`value`, of or for the first part."""


@dataclass(frozen=True)
class Second(Placed[Value]):
    """`value`, of or for the second part."""


type Anywhere[Cause] = Cause | First[Anywhere[Cause]] | Second[Anywhere[Cause]]
"""A `Cause`, in no place or in places at any depth."""


@dataclass(frozen=True)
class InPlace[Message, Place: Placed[object]](Subscription[Place]):
    """What `subscription` gives, in `place`. Its machine steps the
    subscription's at each event in `place`, as the value it places, and at
    each event in no place.
    """

    place: type[Place]
    subscription: Subscription[Message]

    @property
    @override
    def sources(self) -> Sequence[Source]:
        return self.subscription.sources

    @override
    def step(self, event: object) -> tuple[Mealy[Place], Sequence[Place]]:
        return Placing(self.place, self.subscription).step(event)


@dataclass(frozen=True)
class Placing[Message, Place: Placed[object]](Mealy[Place]):
    """The mealy machine of an `InPlace`: `machine`, the state the machine of
    its subscription has reached.
    """

    place: type[Place]
    machine: Mealy[Message]

    @override
    def step(self, event: object) -> tuple[Placing[Message, Place], Sequence[Place]]:
        if isinstance(event, Placed):
            if not isinstance(event, self.place):
                return self, ()
            event = event.value
        machine, messages = self.machine.step(event)
        return Placing(self.place, machine), [self.place(m) for m in messages]


@dataclass(frozen=True)
class MachinePair[S1, M1, V1, C1, S2, M2, V2, C2](
    Machine[
        tuple[S1, S2],
        First[M1] | Second[M2],
        tuple[First[V1], Second[V2]],
        First[C1] | Second[C2],
    ]
):
    """`first` and `second`, side by side. Its state is theirs, as a pair; it
    shows what each shows, holds what each holds, and causes what each causes,
    each in that part's place; and it hands each part what is in its place.
    """

    first: Machine[S1, M1, V1, C1]
    second: Machine[S2, M2, V2, C2]

    @override
    def init(self) -> tuple[S1, S2]:
        return self.first.init(), self.second.init()

    @override
    def update(
        self, state: tuple[S1, S2], message: First[M1] | Second[M2]
    ) -> Next[tuple[S1, S2], First[C1] | Second[C2]]:
        s1, s2 = state
        match message:
            case First(m):
                s1, caused = self.first.update(s1, m)
                return (s1, s2), [First(c) for c in caused]
            case Second(m):
                s2, caused = self.second.update(s2, m)
                return (s1, s2), [Second(c) for c in caused]

    @override
    def view(self, state: tuple[S1, S2]) -> tuple[First[V1], Second[V2]]:
        return First(self.first.view(state[0])), Second(self.second.view(state[1]))

    @override
    def subscriptions(
        self, state: tuple[S1, S2]
    ) -> Sequence[Subscription[First[M1] | Second[M2]]]:
        return (
            *(
                InPlace[M1, First[M1]](First, s)
                for s in self.first.subscriptions(state[0])
            ),
            *(
                InPlace[M2, Second[M2]](Second, s)
                for s in self.second.subscriptions(state[1])
            ),
        )
