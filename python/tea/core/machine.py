"""The two kinds of machine, and what their events and subscriptions are.

A tea machine, `Machine`, is the one shape of a program and of its stateful
parts: `spec/README.md`, "A program". A mealy machine, `Mealy`, is what a
subscription is: a state and a step, with no view and no subscriptions.

An event is a value, of a frozen dataclass, in no place or in a part's
(`Placed`). A program holds subscriptions; a subscription names sources; a
source names nothing.
"""

from collections.abc import Callable, Hashable, Iterable, Mapping, Sequence, Set
from dataclasses import Field, dataclass, fields, is_dataclass
from functools import cache
from math import isnan
from typing import (
    ClassVar,
    Generic,
    Never,
    Protocol,
    TypeIs,
    TypeVar,
    get_origin,
    is_protocol,
    override,
)

get_field: Callable[[object, str], object] = getattr  # typed `object`, not `Any`

type Next[State, Caused = Never] = tuple[State, Sequence[Caused]]
"""What `update` gives: the next state, and the events it causes."""

type Source = type[object]
"""A class of events a host can give (`refuse_unless_class_of_events`). An event
of a source is an instance of it, in no place or in places at any depth.
"""


class Event(Hashable, Protocol):
    """What a host gives and a pump takes: an instance of a frozen dataclass.
    The checker refuses a class given for its instance, `None`, a string, and
    a dataclass not frozen; not one that holds what is no value, which the pump
    asserts (`is_value`).
    """

    __dataclass_fields__: ClassVar[dict[str, Field[object]]]


type Give = Callable[[Event], None]
"""A module gives an event: the host gives it to the pump, behind what is queued."""

Index = TypeVar("Index", bound=int, covariant=True)
"""Which place: a part's index in its row, from 0. Declared, as `Value` is."""

Value = TypeVar("Value", covariant=True)
"""What a place holds. Declared, not inferred: pyright infers a dataclass's own
parameter invariant from Python 3.13 on, counting `__replace__`'s, and then a
message placed by hand has to name its type (microsoft/pyright#10464: as intended).
"""


@dataclass(frozen=True)
class Placed(Generic[Index, Value]):  # noqa: UP046, see `Value`
    """`value`, in the place of the part at `place` in its row (`par.py`). A
    place's type may name its index exactly (`Placed[Literal[0], V]`), so the
    checker tells places apart; one that names `int` leaves that to the run,
    which asserts the index is an `int` from 0, not a `bool`.
    """

    place: Index
    value: Value

    def __post_init__(self) -> None:
        assert type(self.place) is int and self.place >= 0, (
            f"{self!r} is in no place: a place is a part's index in its row, "
            "an `int` from 0"
        )

    def within(self, give: Give) -> tuple[Value, Give]:
        """What it places, and `give` in its place: what is given through that
        is given in this place. What follows a part's output is given so,
        whether the output is a cause (`tea/host/hosting.py`) or a view (`par.py`).

        `value` is what it places with no `give`: for a reader that gives
        nothing, or a parent that drops the place on purpose. An arena that
        reaches a view's input by `value` and gives it gives it in no place,
        to every part that holds its class; nothing checks that none does.
        """
        return self.value, lambda event: give(Placed(self.place, event))


def refuse_unless_class_of_events(form: type[object] | str) -> None:
    """Assert what the type `type[...]` cannot say of a class named as a source
    or as a cause's class: that the run can test an event for it. So it is no
    subscripted generic, and no protocol, which `isinstance` refuses or tests
    by structure alone; and no place class, as places are looked through and no
    event is of one. A trace read back names a class by a string (`tea/record/wire.py`).
    """
    assert get_origin(form) is None and not (
        isinstance(form, type) and (issubclass(form, Placed) or is_protocol(form))
    ), (
        f"{form!r} is no class of events: name the class itself (`Result`, not "
        "`Result[int]`), never a protocol, and never `Placed`: "
        "name what is placed"
    )


def is_value(value: object) -> bool:
    """Whether `value` is a value, as far as hashing and its `==` can tell. A
    value is immutable all through, compared by its key (`key`), and hashable:
    so a run counts it once, and a record of it stays true. An event is one, and so are
    a subscription and what it gives. Hashing refuses a list, a dict, a set or
    a dataclass not frozen, at any depth, and walks the whole value to do so;
    an object compared by identity is refused at the top only.
    """
    try:
        _ = hash(value)
    except TypeError:
        return False
    else:
        return type(value).__eq__ is not object.__eq__


def key(value: object) -> Hashable:
    """What `value` is told apart by: two values are equal just when their keys
    are, and a run counts each once by it. Two are equal when they are of one
    class and their parts are equal: a sequence's items, in order, a set's
    members, a dict's items, and a dataclass instance's fields; a tuple and a
    list are both sequences, a set and a frozenset both sets. Anything else is
    equal by its `==`, but that `nan` is equal to itself. So `True`, `1` and
    `1.0` are three values at any depth, as in a binding of another language,
    and a class is equal to itself alone.
    """
    if type(value) in WHOLE:
        return (type(value), value)
    elif is_dataclass(value) and not isinstance(value, type):
        return (type(value), *(key(get_field(value, f)) for f in names(type(value))))
    elif is_sequence(value):
        return (tuple, *map(key, value))
    elif is_set(value):
        return (frozenset, frozenset(map(key, value)))
    elif is_dict(value):
        return (dict, frozenset((key(k), key(v)) for k, v in value.items()))
    elif isinstance(value, float) and isnan(value):
        return (float,)
    else:
        return (type(value), value)


WHOLE = frozenset((type(None), bool, int, str, type))
"""The classes whose instances have no parts: the commonest, tested first."""


@cache
def names(dataclass: type[Event]) -> tuple[str, ...]:
    """The names of a dataclass's fields, in order."""
    return tuple(f.name for f in fields(dataclass))


def is_sequence(value: object) -> TypeIs[Sequence[object]]:
    return isinstance(value, tuple | list)


def is_set(value: object) -> TypeIs[Set[object]]:
    return isinstance(value, frozenset | set)


def is_dict(value: object) -> TypeIs[Mapping[object, object]]:
    return isinstance(value, dict)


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
    held. It is a value, and so is each message it gives (`is_value`), which
    its run asserts as it is given.
    """

    @property
    def sources(self) -> Sequence[Source]:
        """What it asks its host to give it: the pump causes `Hold` of the
        sources the held subscriptions name. At an event of none of them, its
        machine gives nothing and keeps its state.
        """
        ...

    @property
    def samples(self) -> Sequence[Source]:
        """The sources it samples: of the events of each, its machine gives the
        same if it is given only the latest before each other event. So it
        cannot tell that a host left the rest out. One of an author's own
        samples none unless it says so.
        """
        return ()


@dataclass(frozen=True)
class Each[Message](Subscription[Message]):
    """Each event of the class `source`: the identity over that source."""

    source: type[Message]

    def __post_init__(self) -> None:
        refuse_unless_class_of_events(self.source)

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
    is handed: a program, what its subscriptions give it; a part, what its
    parent hands it. It begins at its first state, having caused nothing;
    at each message it may cause events. Its view, for whoever reads it, and
    its subscriptions, which give it its messages, are functions of its
    state.

    Its functions are pure, and total on what each supports. A bound its types
    cannot carry, a function asserts: handed anything else, it raises
    `AssertionError`.

    Machines compose. `MachineParallel` puts a row of them side by side, as one
    (`par.py`). A parent that holds a part by hand has three duties. Its own
    subscriptions contain each of the part's, and it hands the part what they
    give: nothing checks either. And it shows the part's view in the part's
    place, or hands the part what follows that view itself: the checker refuses
    a view that forgets the place, not one that drops it by `value`. A part is
    given whatever its parent hands it, which may be more than it holds.
    """

    def init(self) -> State: ...

    def update(self, state: State, message: Message, /) -> Next[State, Caused]: ...

    def view(self, state: State, /) -> View: ...

    def subscriptions(self, state: State, /) -> Sequence[Subscription[Message]]:
        """What it holds at `state`. It is given an event only while it holds a
        subscription that gives it: the result of what it caused too, which is
        dropped, silently, if no subscription it holds gives it.
        """
        ...
