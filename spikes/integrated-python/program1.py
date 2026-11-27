"""Acceptance program 1 with hand-written routes: counter < panel < app.

The counter issues `RandomInt` with a reply; the panel adds a reset key.
"""

from dataclasses import dataclass, replace

from adapters import Key, Keydown, RandomInt
from tea import NONE, Program, batch, into

# --- counter ---------------------------------------------------------------


@dataclass(frozen=True)
class KeyPressed:
    key: Key


@dataclass(frozen=True)
class Stepped:
    step: int


type CounterMsg = KeyPressed | Stepped


@dataclass(frozen=True)
class CounterModel:
    count: int = 0
    step: int = 1


def counter_update(msg: CounterMsg, model: CounterModel):
    match msg:
        case KeyPressed(Key("ArrowUp")):
            return replace(model, count=model.count + model.step), NONE
        case KeyPressed(Key("KeyR")):
            return model, into(Stepped, RandomInt(1, 10))
        case KeyPressed():
            return model, NONE
        case Stepped(step):
            return replace(model, step=step), NONE


def counter_subscriptions(model: CounterModel):
    return into(KeyPressed, Keydown())


counter = Program(
    init=(CounterModel(), NONE),
    update=counter_update,
    subscriptions=counter_subscriptions,
)

# --- panel: one counter and a reset key ----------------------------------


@dataclass(frozen=True)
class Counter:
    msg: CounterMsg


@dataclass(frozen=True)
class Reset:
    key: Key


type PanelMsg = Counter | Reset


@dataclass(frozen=True)
class PanelModel:
    counter: CounterModel = CounterModel()


def panel_update(msg: PanelMsg, model: PanelModel):
    match msg:
        case Counter(inner):
            child, cmd = counter.update(inner, model.counter)
            return PanelModel(child), into(Counter, cmd)
        case Reset(Key("Escape")):
            return PanelModel(), NONE
        case Reset():
            return model, NONE


def panel_subscriptions(model: PanelModel):
    return batch(
        into(Counter, counter.subscriptions(model.counter)),
        into(Reset, Keydown()),
    )


panel = Program(
    init=(PanelModel(), NONE),
    update=panel_update,
    subscriptions=panel_subscriptions,
)

# --- app -------------------------------------------------------------------


@dataclass(frozen=True)
class Panel:
    msg: PanelMsg


@dataclass(frozen=True)
class AppModel:
    panel: PanelModel = PanelModel()


def app_update(msg: Panel, model: AppModel):
    match msg:
        case Panel(inner):
            child, cmd = panel.update(inner, model.panel)
            return AppModel(child), into(Panel, cmd)


def app_subscriptions(model: AppModel):
    return into(Panel, panel.subscriptions(model.panel))


app = Program(
    init=(AppModel(), NONE),
    update=app_update,
    subscriptions=app_subscriptions,
)
