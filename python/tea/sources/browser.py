"""The sources of messages a browser host offers: what a program's subscriptions
may name there. Another arena (a terminal, a server) offers its own.
"""

from collections.abc import Callable
from dataclasses import dataclass
from typing import Never, NewType

from . import sources


@dataclass(frozen=True)
class Frames(sources.Subscription[Never]):
    """Re-read the views at the display's rate. Its source sends no message."""


Key = NewType("Key", str)  # a key's name, as the browser reports it: " ", "r"


@dataclass(frozen=True)
class KeyDowns[Message](sources.Subscription[Message]):
    """Each key-down, as `message(key)`."""

    message: Callable[[Key], Message]
