from dataclasses import dataclass
from typing import Protocol


class Engine:
    def start(self) -> None:
        pass

    @property
    def running(self) -> bool:
        return True


@dataclass
class Settings:
    speed: int


class Startable(Protocol):
    def start(self) -> None: ...


class Car:
    def __init__(self, engine: Engine) -> None:
        self.engine = engine
