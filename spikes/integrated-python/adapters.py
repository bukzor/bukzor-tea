"""Fake adapters, each instantiated per run: keyboard, dice, frames, a GPU.

Each is written against the core's public surface only (P3). The fakes stand
in for the browser; a test drives them by hand.
"""

from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Never

from tea import Cancel, CmdLeaf, Handlers, Reply, Sources, SubLeaf, handler, source


@dataclass(frozen=True)
class Key:
    code: str


@dataclass(frozen=True)
class Keydown(SubLeaf[Key, "Keydown"]):
    pass


class Keyboard:
    """A key source; `press` replies to every live listener."""

    def __init__(self) -> None:
        self.listeners: list[Reply[Key]] = []
        self.sources = source(Keydown, self._start)

    def _start(self, sub: Keydown, reply: Reply[Key]) -> Cancel:
        self.listeners.append(reply)
        return lambda: self.listeners.remove(reply)

    def press(self, code: str) -> None:
        for reply in list(self.listeners):
            reply(Key(code))


@dataclass(frozen=True)
class RandomInt(CmdLeaf[int, "RandomInt"]):
    min: int
    max: int


class Dice:
    """`RandomInt` replying `value`: at once, or on `release()` if deferred."""

    def __init__(self, value: int, deferred: bool = False) -> None:
        self.value, self.deferred = value, deferred
        self.pending: list[Reply[int]] = []
        self.cancelled = 0
        self.handlers = handler(RandomInt, self._perform)

    def _perform(self, cmd: RandomInt, reply: Reply[int]) -> Cancel | None:
        if not self.deferred:
            reply(self.value)
            return None
        self.pending.append(reply)
        return self._cancel

    def _cancel(self) -> None:
        self.cancelled += 1

    def release(self) -> None:
        for reply in self.pending:
            reply(self.value)
        self.pending.clear()


@dataclass(frozen=True)
class Frame:
    time: float


@dataclass(frozen=True)
class Frames(SubLeaf[Frame, "Frames"]):
    pass


class Clock:
    """A frame source; `tick` replies once to every live listener."""

    def __init__(self) -> None:
        self.listeners: list[Reply[Frame]] = []
        self.sources = source(Frames, self._start)

    def _start(self, sub: Frames, reply: Reply[Frame]) -> Cancel:
        self.listeners.append(reply)
        return lambda: self.listeners.remove(reply)

    def tick(self, time: float) -> None:
        for reply in list(self.listeners):
            reply(Frame(time))


# --- GPU: a source owns the device; draws reach it by name ---------------


@dataclass
class FakeDevice:
    canvas: str
    draws: list[object] = field(default_factory=list[object])
    destroyed: bool = False


@dataclass
class FakeGpu:
    """Acquisition completes only when the test calls `grant()`."""

    devices: list[FakeDevice] = field(default_factory=list[FakeDevice])
    waiting: list[Callable[[FakeDevice], None]] = field(
        default_factory=list[Callable[[FakeDevice], None]]
    )

    def grant(self) -> None:
        waiting, self.waiting = self.waiting, []
        for done in waiting:
            device = FakeDevice("?")
            self.devices.append(device)
            done(device)

    def live(self) -> int:
        return sum(not d.destroyed for d in self.devices)


@dataclass(frozen=True)
class Ready:
    canvas: str


@dataclass(frozen=True)
class Device(SubLeaf[Ready, "Device"]):
    canvas: str


@dataclass(frozen=True)
class Scene:
    angle: float
    hue: int


@dataclass(frozen=True)
class Draw(CmdLeaf[Never, "Draw"]):
    canvas: str
    scene: Scene


def gpu_owner(gpu: FakeGpu) -> tuple[Handlers[Draw], Sources[Device]]:
    """A per-run scope in which the source and the draw handler share devices."""
    devices: dict[str, FakeDevice] = {}

    def start(sub: Device, reply: Reply[Ready]) -> Cancel:
        stopped = False

        def acquired(device: FakeDevice) -> None:
            if stopped:  # a device that arrives after stop is destroyed at once
                device.destroyed = True
                return
            device.canvas = sub.canvas
            devices[sub.canvas] = device
            reply(Ready(sub.canvas))

        def stop() -> None:
            nonlocal stopped
            stopped = True
            device = devices.pop(sub.canvas, None)
            if device:
                device.destroyed = True

        gpu.waiting.append(acquired)
        return stop

    def draw(cmd: Draw, reply: Reply[Never]) -> None:
        device = devices.get(cmd.canvas)
        if device:  # a draw to a name with no live device is dropped
            device.draws.append(cmd.scene)

    return handler(Draw, draw), source(Device, start)
