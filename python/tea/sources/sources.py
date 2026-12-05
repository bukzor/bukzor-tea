"""What a program names of its host: the sources of messages it subscribes to,
and the commands it sends. Each arena's host offers its own (`browser.py`); the
ones every host has are here.
"""

from collections.abc import Callable
from dataclasses import dataclass
from types import get_original_bases
from typing import Never, NewType, get_args, get_origin

from ..wire import Data, Kind, is_of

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
    """A command sent, and the outcome it was answered with: the message its
    answer arrives as.
    """

    command: C
    outcome: Outcome


def is_outcome(value: Data, command: Command[object]) -> bool:
    """`value` is of the type `command` is answered with: the `Outcome` its class
    names.
    """
    (base,) = [b for b in base_classes(type(command)) if get_origin(b) is Command]
    (outcome,) = type_arguments(base)
    return is_of(value, outcome)


@dataclass(frozen=True)
class Now(Command[Instant]):
    """What time it is, by the world's clock."""


class Subscription[Message]:
    """A source of messages a machine wants kept running. Each arena's host
    defines the kinds it offers (`browser.py`), as frozen dataclasses: the loop
    only compares them, and the wire names each by its class. A source that sends
    messages names the kind they arrive as.
    """


@dataclass(frozen=True)
class Inbox[Message](Subscription[Message]):
    """Messages of the kind `message`, from whatever outside source the host
    wires to it.
    """

    message: Kind[Message]


@dataclass(frozen=True)
class Watch(Subscription[Never]):
    """Re-read the level-outputs whenever the outcome of `command` changes. Its
    source sends no message.
    """

    command: type[Command[object]]
