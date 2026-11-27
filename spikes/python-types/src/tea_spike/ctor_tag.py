"""Shape 3, constructor as tag: `into(Stepped, cmd)` routes each reply `r` to
`Stepped(r)`. The tag is a class: named, importable, picklable, compared by
identity, and also the message's type for `match`.

Acceptance program 1: `counter` inside `panel` inside `app`.
"""

from collections.abc import Callable
from dataclasses import dataclass, replace
from typing import Any, overload

from .core import NONE, Cmd, Program, Route, Sub, batch
from .keyboard import Key, Keydown
from .random_int import RandomInt


@dataclass(frozen=True)
class Into[M, L](Route[M, L]):
    ctor: Callable[[object], M]
    of: object

    def child(self) -> object:
        return self.of

    def wrap(self, value: object) -> M:
        return self.ctor(value)


@overload
def into[R, M, L](ctor: Callable[[R], M], of: Cmd[R, L]) -> Cmd[M, L]: ...
@overload
def into[R, M, L](ctor: Callable[[R], M], of: Sub[R, L]) -> Sub[M, L]: ...
def into(ctor: Callable[[Any], object], of: object) -> object:
    """Route through a class. The checker sees only a callable, so a lambda
    type-checks; the class requirement is enforced here, at runtime."""
    assert isinstance(ctor, type), ctor
    return of if of == NONE else Into[object, object](ctor, of)


# --- counter -------------------------------------------------------------


@dataclass(frozen=True)
class KeyPressed:
    value: Key


@dataclass(frozen=True)
class Stepped:
    value: int


type CounterMsg = KeyPressed | Stepped


@dataclass(frozen=True)
class CounterModel:
    count: int = 0
    step: int = 1


def counter_update(msg: CounterMsg, model: CounterModel):
    match msg:
        case KeyPressed(Key(code="ArrowUp")):
            return replace(model, count=model.count + model.step), NONE
        case KeyPressed(Key(code="KeyR")):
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

# --- panel: one counter, plus a reset key ----------------------------------


@dataclass(frozen=True)
class Counter:
    value: CounterMsg


@dataclass(frozen=True)
class Reset:
    value: Key


type PanelMsg = Counter | Reset


@dataclass(frozen=True)
class PanelModel:
    counter: CounterModel = CounterModel()


def panel_update(msg: PanelMsg, model: PanelModel):
    match msg:
        case Counter(inner):
            child, cmd = counter.update(inner, model.counter)
            return PanelModel(child), into(Counter, cmd)
        case Reset():
            return PanelModel(), NONE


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

# --- app -----------------------------------------------------------------


@dataclass(frozen=True)
class Panel:
    value: PanelMsg


type AppMsg = Panel


@dataclass(frozen=True)
class AppModel:
    panel: PanelModel = PanelModel()


def app_update(msg: AppMsg, model: AppModel):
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
