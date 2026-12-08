"""A row of tea machines side by side, as one: `MachineParallel`; and the row of
two, `MachinePair`. A part is told apart by its place, its index in the row, and
has no name. What it is given, causes, shows and holds is placed; whoever
performs a placed cause or shows a placed view gives what follows it in the same
place (`Placed.within`), so each part is given what its own subscriptions give.
"""

from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import Literal, Protocol, overload, override

from .machine import Machine, Mealy, Next, Placed, Source, Subscription

type Anywhere[Cause] = Cause | Placed[int, Anywhere[Cause]]
"""A `Cause`, in no place or in places at any depth."""


@dataclass(frozen=True)
class InPlace[Message, Index: int](Subscription[Placed[Index, Message]]):
    """What `subscription` gives, at `place`. Its machine steps the
    subscription's at each event at `place`, as the value it places, and at
    each event in no place.
    """

    place: Index
    subscription: Subscription[Message]

    @property
    @override
    def sources(self) -> Sequence[Source]:
        return self.subscription.sources

    @property
    @override
    def samples(self) -> Sequence[Source]:
        return self.subscription.samples

    @override
    def step(
        self, event: object
    ) -> tuple[Mealy[Placed[Index, Message]], Sequence[Placed[Index, Message]]]:
        return Placing(self.place, self.subscription).step(event)


@dataclass(frozen=True)
class Placing[Message, Index: int](Mealy[Placed[Index, Message]]):
    """The mealy machine of an `InPlace`: `machine`, the state the machine of
    its subscription has reached.
    """

    place: Index
    machine: Mealy[Message]

    @override
    def step(
        self, event: object
    ) -> tuple[Placing[Message, Index], Sequence[Placed[Index, Message]]]:
        if isinstance(event, Placed):
            if event.place != self.place:
                return self, ()
            event = event.value
        machine, messages = self.machine.step(event)
        return Placing(self.place, machine), [Placed(self.place, m) for m in messages]


class Part(Protocol):
    """A tea machine as its row holds it, its types unsaid: the row's own type
    says them (`MachineParallel.__new__`).
    """

    def init(self) -> object: ...

    @property
    def update(self) -> Callable[..., Next[object, object]]: ...

    @property
    def view(self) -> Callable[..., object]: ...

    @property
    def subscriptions(self) -> Callable[..., Sequence[Subscription[object]]]: ...


type States = tuple[object, ...]
"""A row's state: each part's, at its index."""


@dataclass(frozen=True, init=False)
class MachineParallel(
    Machine[
        States,
        Placed[int, object],
        tuple[Placed[int, object], ...],
        Placed[int, object],
    ]
):
    """`parts`, side by side. Its state is theirs, in a row; it shows what each
    shows, holds what each holds, and causes what each causes, each at that
    part's place; and it hands each part what is at its place.

    Its type is said by `__new__`: for two or three parts, of any machines,
    exactly, each place by its index; for more, of parts of one type, each
    place an `int`. What that type lets through, the run asserts: a place is an
    index of a part, and a state has one for each part. The checker does not
    hold those signatures to the body: `par_test.py` states what each must say
    (`DescribeTheTypeOfARow`), and the tests that run a row hold the body to it.
    """

    parts: tuple[Part, ...]

    @overload
    def __new__[S0, M0, V0, C0, S1, M1, V1, C1](
        cls, p0: Machine[S0, M0, V0, C0], p1: Machine[S1, M1, V1, C1], /
    ) -> Machine[
        tuple[S0, S1],
        Placed[Literal[0], M0] | Placed[Literal[1], M1],
        tuple[Placed[Literal[0], V0], Placed[Literal[1], V1]],
        Placed[Literal[0], C0] | Placed[Literal[1], C1],
    ]: ...

    @overload
    def __new__[S0, M0, V0, C0, S1, M1, V1, C1, S2, M2, V2, C2](
        cls,
        p0: Machine[S0, M0, V0, C0],
        p1: Machine[S1, M1, V1, C1],
        p2: Machine[S2, M2, V2, C2],
        /,
    ) -> Machine[
        tuple[S0, S1, S2],
        Placed[Literal[0], M0] | Placed[Literal[1], M1] | Placed[Literal[2], M2],
        tuple[Placed[Literal[0], V0], Placed[Literal[1], V1], Placed[Literal[2], V2]],
        Placed[Literal[0], C0] | Placed[Literal[1], C1] | Placed[Literal[2], C2],
    ]: ...

    @overload
    def __new__[S, M, V, C](
        cls, *parts: Machine[S, M, V, C]
    ) -> Machine[
        tuple[S, ...], Placed[int, M], tuple[Placed[int, V], ...], Placed[int, C]
    ]: ...

    def __new__(cls, *parts: Part) -> object:
        return super().__new__(cls)

    def __init__(self, *parts: Part) -> None:
        object.__setattr__(self, "parts", parts)

    def _assert_one_state_per_part(self, state: States) -> None:
        assert len(state) == len(self.parts), (
            f"{state!r} is no state of a row of {len(self.parts)}: it holds one "
            "state for each part"
        )

    @override
    def init(self) -> States:
        return tuple(part.init() for part in self.parts)

    @override
    def update(
        self, state: States, message: Placed[int, object]
    ) -> Next[States, Placed[int, object]]:
        self._assert_one_state_per_part(state)
        i = message.place
        assert i < len(self.parts), (
            f"{message!r} is at no place of a row of {len(self.parts)}"
        )
        s, caused = self.parts[i].update(state[i], message.value)
        return (*state[:i], s, *state[i + 1 :]), [Placed(i, c) for c in caused]

    @override
    def view(self, state: States) -> tuple[Placed[int, object], ...]:
        self._assert_one_state_per_part(state)
        return tuple(
            Placed(i, part.view(s))
            for i, (part, s) in enumerate(zip(self.parts, state, strict=True))
        )

    @override
    def subscriptions(
        self, state: States
    ) -> Sequence[Subscription[Placed[int, object]]]:
        self._assert_one_state_per_part(state)
        return tuple(
            InPlace(i, subscription)
            for i, (part, s) in enumerate(zip(self.parts, state, strict=True))
            for subscription in part.subscriptions(s)
        )


class MachinePair(MachineParallel):
    """`first` and `second`, side by side: the row of two."""

    def __new__[S0, M0, V0, C0, S1, M1, V1, C1](
        cls, first: Machine[S0, M0, V0, C0], second: Machine[S1, M1, V1, C1], /
    ) -> Machine[
        tuple[S0, S1],
        Placed[Literal[0], M0] | Placed[Literal[1], M1],
        tuple[Placed[Literal[0], V0], Placed[Literal[1], V1]],
        Placed[Literal[0], C0] | Placed[Literal[1], C1],
    ]:
        return MachineParallel.__new__(cls, first, second)

    def __init__[S0, M0, V0, C0, S1, M1, V1, C1](
        self, first: Machine[S0, M0, V0, C0], second: Machine[S1, M1, V1, C1], /
    ) -> None:
        super().__init__(first, second)
