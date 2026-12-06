"""What a program names of its host: the commands it sends, and the sources of
events it subscribes to. Each arena's host offers its own (`browser.py`); those
every host offers are here.

A command and the source its effects are seen at belong together, as one module
of the host that offers both.
"""

from collections.abc import Callable
from dataclasses import dataclass
from types import get_original_bases
from typing import NewType, get_args, get_origin

Instant = NewType("Instant", int)  # a point in time, in whole ms

base_classes: Callable[[type], tuple[object, ...]] = get_original_bases
"""`get_original_bases`, typed to return the unknown values they are, not `Any`."""
type_arguments: Callable[[object], tuple[object, ...]] = get_args
"""`get_args`, likewise."""


class Command:
    """What a program asks its host to do. It only causes: it is never answered.
    A program that wants to see what it caused holds a subscription to it.
    """


class Subscription[Value]:
    """A source of events a machine wants kept running, typed by the value each
    event carries. Each arena's host defines the sources it offers (`browser.py`),
    as frozen dataclasses: the loop only compares them, and a trace names each
    by its class.
    """


@dataclass(frozen=True)
class Event[S: Subscription[object] = Subscription[object], Value = object]:
    """The subscription an event came from, and the value its source gave."""

    subscription: S
    value: Value


def value_type(subscription: Subscription[object]) -> object:
    """The type of the value each event of `subscription` carries: the one type
    argument its class gives `Subscription`.
    """
    (base,) = [
        b for b in base_classes(type(subscription)) if get_origin(b) is Subscription
    ]
    (argument,) = type_arguments(base)
    return argument


def is_of(value: object, form: object) -> bool:
    """`value` has the type `form` names, exactly: a NewType names its supertype,
    and None names itself.
    """
    if form is None:
        return value is None
    else:
        return type(value) is getattr(form, "__supertype__", form)


@dataclass(frozen=True)
class Time(Subscription[Instant]):
    """The world's clock, a dense source: it gives an event only when read, by
    `Read(Time())`, and the event's value is the time it was read.
    """


@dataclass(frozen=True)
class Read(Command):
    """Take one reading of `source`, which gives it as one event."""

    source: Subscription[object]
