"""The sources of events a browser host offers: what a program's subscriptions
may name there. Another arena (a terminal, a server) offers its own.
"""

from dataclasses import dataclass
from typing import NewType

from . import host

Key = NewType("Key", str)  # a key's name, as the browser reports it: " ", "r"


@dataclass(frozen=True)
class KeyDowns(host.Subscription[Key]):
    """Each key-down, giving the key's name."""


@dataclass(frozen=True)
class Frames(host.Subscription[host.Instant]):
    """Each animation frame, giving the instant it is drawn for."""
