"""Adapter: keydown subscription. Replies with a plain record, never an event."""

from dataclasses import dataclass

from .core import Cancel, Reply, SubLeaf, source


@dataclass(frozen=True)
class Key:
    code: str
    ctrl: bool = False
    alt: bool = False
    shift: bool = False
    meta: bool = False
    repeat: bool = False


@dataclass(frozen=True)
class Keydown(SubLeaf[Key, "Keydown"]):
    pass


def start_keydown(sub: Keydown, reply: Reply[Key]) -> Cancel:
    """Stand-in: this spike has no event loop to listen on."""
    return lambda: None


sources = source(Keydown, start_keydown)
