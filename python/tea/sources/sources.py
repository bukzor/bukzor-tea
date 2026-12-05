"""What a program names of its host: the sources of messages it subscribes to,
and the commands it sends. Each arena's host offers its own (`browser.py`); the
ones every host has are here.
"""

from dataclasses import dataclass
from typing import Never, NewType

from ..wire import Kind

Instant = NewType("Instant", int)  # a point in time, in whole ms


class Command[Outcome]:
    """What a program asks of its host, typed by the outcome it is answered with.
    Sent in a request, an edge, it is answered once, as a message. One whose
    outcome always exists, is cheap to read and has no effect may instead be
    held, a level, and answered in every call's level-input.
    """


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
