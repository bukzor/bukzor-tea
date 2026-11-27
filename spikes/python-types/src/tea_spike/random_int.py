"""Adapter: a command with a reply."""

import random
from dataclasses import dataclass

from .core import CmdLeaf, Reply, handler


@dataclass(frozen=True)
class RandomInt(CmdLeaf[int, "RandomInt"]):
    min: int
    max: int


def perform_random_int(cmd: RandomInt, reply: Reply[int]) -> None:
    reply(random.randint(cmd.min, cmd.max))


handlers = handler(RandomInt, perform_random_int)
