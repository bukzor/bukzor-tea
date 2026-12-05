"""What a program names of its host: the sources of events it subscribes to, and
the commands it sends. Each arena's host offers its own (`browser.py`); the ones
every host has are here.
"""

from collections.abc import Callable
from dataclasses import dataclass
from types import get_original_bases
from typing import Never, NewType, get_args, get_origin

from ..wire import Data, is_of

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


def fits(output: Command[object] | Subscription[object], value: Data) -> bool:
    """`value` is of the type `output` is typed by: the one type argument its
    class gives `Command` or `Subscription`.
    """
    (base,) = [
        b
        for b in base_classes(type(output))
        if get_origin(b) in (Command, Subscription)
    ]
    (argument,) = type_arguments(base)
    return is_of(value, argument)


@dataclass(frozen=True)
class Now(Command[Instant]):
    """What time it is, by the world's clock."""


@dataclass(frozen=True)
class Watch(Subscription[Never]):
    """Re-read the level-outputs whenever the outcome of `command` changes. Its
    source gives no event.
    """

    command: Command[object]
