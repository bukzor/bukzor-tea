"""Cut-down acceptance program 2: a source owns the device, and each frame
message emits one draw command addressed to it by name."""

from dataclasses import dataclass, replace

from adapters import Device, Draw, Frame, Frames, Ready, Scene
from tea import NONE, Program, batch, into

CANVAS = "main"


@dataclass(frozen=True)
class GpuReady:
    ready: Ready


@dataclass(frozen=True)
class Ticked:
    frame: Frame


@dataclass(frozen=True)
class Hue:
    hue: int


type Msg = GpuReady | Ticked | Hue


@dataclass(frozen=True)
class Model:
    ready: bool = False
    angle: float = 0.0
    hue: int = 0


def update(msg: Msg, model: Model):
    match msg:
        case GpuReady():
            return replace(model, ready=True), NONE
        case Ticked(Frame(time)):
            model = replace(model, angle=time / 1000)
            return model, Draw(CANVAS, Scene(model.angle, model.hue))
        case Hue(hue):
            return replace(model, hue=hue), NONE


def subscriptions(model: Model):
    device = into(GpuReady, Device(CANVAS))
    return batch(device, into(Ticked, Frames())) if model.ready else device


program: Program[Model, Msg, Draw, Device | Frames] = Program(
    init=(Model(), NONE), update=update, subscriptions=subscriptions
)
