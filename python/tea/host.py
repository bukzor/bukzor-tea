"""What an event and a subscription are, and the events every host offers.

An event is a frozen dataclass instance. A subscription is a class of events: a
tag to match an event against, never called to build one. A generic class
given arguments (`Sampled[Time, KeyDown]`) is a subscription to the events of
that class whose fields typed by its parameters are of the arguments.

Each arena's host offers its own events beside these (`browser.py`).
"""

from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from operator import attrgetter
from typing import NewType, TypeIs, get_args, get_origin, get_type_hints

Instant = NewType("Instant", int)  # a point in time, in whole ms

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


@dataclass(frozen=True)
class Time:
    """A reading of the world's clock, a dense source: there is one only when it
    is read, by `Read(Time)`.
    """

    now: Instant


@dataclass(frozen=True)
class Read:
    """Cause one reading of the dense source whose readings are `source`'s."""

    source: type[object]
