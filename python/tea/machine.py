"""A machine, the one shape of a program and of its stateful parts:
`spec/README.md`, "A program". And what its events and subscriptions are.

An event is a frozen dataclass instance. A subscription is a frozen dataclass
that matches events: `Each(Ask)` matches each `Ask`.
"""

from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from operator import attrgetter
from typing import (
    Never,
    Protocol,
    TypeIs,
    get_args,
    get_origin,
    get_type_hints,
    override,
)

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


class_of: Callable[[object], object] = type  # typed `object`, since the checker
# holds that no class `is` an `object`
origin_of: Callable[[object], object] = get_origin  # typed `object`, not `Any`
arguments_of: Callable[[object], tuple[object, ...]] = get_args  # likewise
field_types: Callable[[object], Mapping[str, object]] = get_type_hints  # likewise
get_field: Callable[[object, str], object] = getattr  # likewise
type_parameters: Callable[[object], tuple[object, ...]] = attrgetter("__type_params__")


def is_of(event: object, subscription: object) -> bool:
    """`event` is of `subscription`: an instance of its class, exactly, and each
    field typed by a parameter of the class is of that parameter's argument.
    """
    origin, cls = origin_of(subscription), class_of(event)
    if origin is None:
        return cls is subscription
    elif cls is origin:
        arguments = arguments_of(subscription)
        bound = dict(zip(type_parameters(origin), arguments, strict=True))
        return all(
            is_of(get_field(event, name), bound[form])
            for name, form in field_types(origin).items()
            if form in bound
        )
    else:
        return False


def is_held[Message](
    event: object, subscriptions: Sequence[type[Message]]
) -> TypeIs[Message]:
    """`event` is of one of `subscriptions`. Checked, not assumed."""
    return any(is_of(event, s) for s in subscriptions)


def is_subscription(form: object) -> TypeIs[type[object]]:
    """`form` is a class, or a class given arguments, which the checker reads as
    a class.
    """
    return isinstance(form, type) or isinstance(origin_of(form), type)
