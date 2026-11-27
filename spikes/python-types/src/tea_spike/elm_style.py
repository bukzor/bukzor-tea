"""Shape 2, Elm-style: `map(f, cmd)` routes each reply `r` to `f(r)`, for any
callable `f`. Messages and models are shape 3's; only the routing differs.

Acceptance program 1, with named module-level mappers (Q2 needs them).
"""

from collections.abc import Callable
from dataclasses import dataclass, replace
from typing import Any, overload

from .core import NONE, Cmd, Program, Route, Sub, batch
from .ctor_tag import (
    AppModel,
    AppMsg,
    Counter,
    CounterModel,
    CounterMsg,
    KeyPressed,
    Panel,
    PanelModel,
    PanelMsg,
    Reset,
    Stepped,
)
from .keyboard import Key, Keydown
from .random_int import RandomInt


@dataclass(frozen=True)
class Mapped[M, L](Route[M, L]):
    fn: Callable[[object], M]
    of: object

    def child(self) -> object:
        return self.of

    def wrap(self, value: object) -> M:
        return self.fn(value)


@overload
def map[R, M, L](fn: Callable[[R], M], of: Cmd[R, L]) -> Cmd[M, L]: ...
@overload
def map[R, M, L](fn: Callable[[R], M], of: Sub[R, L]) -> Sub[M, L]: ...
def map(fn: Callable[[Any], object], of: object) -> object:
    return of if of == NONE else Mapped[object, object](fn, of)


# --- counter -------------------------------------------------------------


def got_step(step: int) -> CounterMsg:
    return Stepped(step)


def got_key(key: Key) -> CounterMsg:
    return KeyPressed(key)


def counter_update(msg: CounterMsg, model: CounterModel):
    match msg:
        case KeyPressed(Key(code="ArrowUp")):
            return replace(model, count=model.count + model.step), NONE
        case KeyPressed(Key(code="KeyR")):
            return model, map(got_step, RandomInt(1, 10))
        case KeyPressed():
            return model, NONE
        case Stepped(step):
            return replace(model, step=step), NONE


def counter_subscriptions(model: CounterModel):
    return map(got_key, Keydown())


counter = Program(
    init=(CounterModel(), NONE),
    update=counter_update,
    subscriptions=counter_subscriptions,
)

# --- panel ---------------------------------------------------------------


def from_counter(msg: CounterMsg) -> PanelMsg:
    return Counter(msg)


def panel_update(msg: PanelMsg, model: PanelModel):
    match msg:
        case Counter(inner):
            child, cmd = counter.update(inner, model.counter)
            return PanelModel(child), map(from_counter, cmd)
        case Reset():
            return PanelModel(), NONE


def panel_subscriptions(model: PanelModel):
    return batch(
        map(from_counter, counter.subscriptions(model.counter)),
        map(Reset, Keydown()),
    )


panel = Program(
    init=(PanelModel(), NONE),
    update=panel_update,
    subscriptions=panel_subscriptions,
)

# --- app -----------------------------------------------------------------


def app_update(msg: AppMsg, model: AppModel):
    match msg:
        case Panel(inner):
            child, cmd = panel.update(inner, model.panel)
            return AppModel(child), map(Panel, cmd)


def app_subscriptions(model: AppModel):
    return map(Panel, panel.subscriptions(model.panel))


app = Program(
    init=(AppModel(), NONE),
    update=app_update,
    subscriptions=app_subscriptions,
)
