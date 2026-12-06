"""The events a browser host offers: what a program may hold there. Another
arena (a terminal, a server) offers its own.
"""

from dataclasses import dataclass
from typing import NewType

Key = NewType("Key", str)  # a key's name, as the browser reports it: " ", "r"


@dataclass(frozen=True)
class KeyDown:
    """A key went down."""

    key: Key


@dataclass(frozen=True)
class Frame:
    """An animation frame: it is time to draw."""
