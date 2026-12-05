"""What a program names of its host: the sources of events it subscribes to, and
the commands it sends, and the data the host gives back. Each arena's host offers
its own sources (`browser.py`); the ones every host has are here.

A program never sees `Data` as such. It exists where a value crosses from the
host: an event's value, a response's outcome.
"""

from collections.abc import Callable
from dataclasses import dataclass
from types import get_original_bases
from typing import Never, NewType, get_args, get_origin

type Data = None | bool | int | str | list[Data] | dict[str, Data]

Instant = NewType("Instant", int)  # a point in time, in whole ms

base_classes: Callable[[type], tuple[object, ...]] = get_original_bases
"""`get_original_bases`, typed to return the unknown values they are, not `Any`."""
type_arguments: Callable[[object], tuple[object, ...]] = get_args
"""`get_args`, likewise."""


class Command[Outcome]:
    """What a program asks of its host, typed by the outcome it is answered with.
    Sent, an edge, it is answered once, as a reply. One whose outcome always
    exists, is cheap to read and has no effect may instead be held, a level, and
    answered in every call's level-input.
    """


@dataclass(frozen=True)
class Reply[C: Command[object], Outcome]:
    """A command sent, and the outcome it was answered with."""

    command: C
    outcome: Outcome


class Subscription[Value]:
    """A source of events a machine wants kept running, typed by the value each
    event carries. Each arena's host defines the sources it offers (`browser.py`),
    as frozen dataclasses: the loop only compares them, and the wire names each
    by its class.
    """


@dataclass(frozen=True)
class Event[S: Subscription[object], Value]:
    """The subscription an event came from, and the value its source gave."""

    subscription: S
    value: Value


def gives(origin: Command[object] | Subscription[object], value: Data) -> bool:
    """`origin` gives `value`: the command is answered with it, or the
    subscription's source gives it. `value` is of the type `origin` is typed by,
    the one type argument its class gives `Command` or `Subscription`.
    """
    (base,) = [
        b
        for b in base_classes(type(origin))
        if get_origin(b) in (Command, Subscription)
    ]
    (argument,) = type_arguments(base)
    return is_of(value, argument)


def is_of(value: Data, form: object) -> bool:
    """`value` has the type `form` names, exactly: a NewType names its supertype,
    and None names itself.
    """
    if form is None:
        return value is None
    else:
        return type(value) is getattr(form, "__supertype__", form)


@dataclass(frozen=True)
class Now(Command[Instant]):
    """What time it is, by the world's clock."""


@dataclass(frozen=True)
class Watch(Subscription[Never]):
    """Re-read the level-outputs whenever the outcome of `command` changes. Its
    source gives no event.
    """

    command: Command[object]
