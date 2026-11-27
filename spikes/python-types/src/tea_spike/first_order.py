"""Shape 1, first-order: `tag("Step", cmd)` routes each reply `r` to the
envelope `Tagged("Step", r)`. Tags are strings; the core dictates the envelope.

Acceptance program 1: `counter` inside `panel` inside `app`.
"""

from dataclasses import dataclass, replace
from typing import Generic, Literal, LiteralString, TypeVar, cast, overload

from .core import NONE, Cmd, Program, Route, Sub, batch
from .keyboard import Key, Keydown
from .random_int import RandomInt

K = TypeVar("K", bound=LiteralString, covariant=True)
V = TypeVar("V", covariant=True)


@dataclass(frozen=True)
class Tagged(Generic[K, V]):  # noqa: UP046 -- see docstring
    """The message envelope. `K` must be bound by `LiteralString`, or pyright
    widens `"Step"` to `str` and no message union matches. The variance is
    declared because Python 3.13's synthesized `__replace__` makes an inferred
    (PEP 695) dataclass parameter invariant, which rejects a nested message
    literal such as `Tagged("Panel", Tagged("Counter", Tagged("Key", key)))`."""

    type: K
    value: V


@dataclass(frozen=True)
class Tag[M, L](Route[M, L]):
    type: LiteralString
    of: object

    def child(self) -> object:
        return self.of

    def wrap(self, value: object) -> M:
        return cast(M, Tagged(self.type, value))


@overload
def tag[K: LiteralString, R, L](type: K, of: Cmd[R, L]) -> Cmd[Tagged[K, R], L]: ...
@overload
def tag[K: LiteralString, R, L](type: K, of: Sub[R, L]) -> Sub[Tagged[K, R], L]: ...
def tag(type: LiteralString, of: object) -> object:
    return of if of == NONE else Tag[object, object](type, of)


# --- counter -------------------------------------------------------------

type CounterMsg = Tagged[Literal["Key"], Key] | Tagged[Literal["Step"], int]


@dataclass(frozen=True)
class CounterModel:
    count: int = 0
    step: int = 1


def counter_update(msg: CounterMsg, model: CounterModel):
    match msg:
        case Tagged("Key", Key(code="ArrowUp")):
            return replace(model, count=model.count + model.step), NONE
        case Tagged("Key", Key(code="KeyR")):
            return model, tag("Step", RandomInt(1, 10))
        case Tagged("Key"):
            return model, NONE
        case Tagged("Step", step):
            return replace(model, step=step), NONE


def counter_subscriptions(model: CounterModel):
    return tag("Key", Keydown())


counter = Program(
    init=(CounterModel(), NONE),
    update=counter_update,
    subscriptions=counter_subscriptions,
)

# --- panel ---------------------------------------------------------------

type PanelMsg = Tagged[Literal["Counter"], CounterMsg] | Tagged[Literal["Reset"], Key]


@dataclass(frozen=True)
class PanelModel:
    counter: CounterModel = CounterModel()


def panel_update(msg: PanelMsg, model: PanelModel):
    match msg:
        case Tagged("Counter", inner):
            child, cmd = counter.update(inner, model.counter)
            return PanelModel(child), tag("Counter", cmd)
        case Tagged("Reset"):
            return PanelModel(), NONE


def panel_subscriptions(model: PanelModel):
    return batch(
        tag("Counter", counter.subscriptions(model.counter)),
        tag("Reset", Keydown()),
    )


panel = Program(
    init=(PanelModel(), NONE),
    update=panel_update,
    subscriptions=panel_subscriptions,
)

# --- app -----------------------------------------------------------------

type AppMsg = Tagged[Literal["Panel"], PanelMsg]


@dataclass(frozen=True)
class AppModel:
    panel: PanelModel = PanelModel()


def app_update(msg: AppMsg, model: AppModel):
    match msg:
        case Tagged("Panel", inner):
            child, cmd = panel.update(inner, model.panel)
            return AppModel(child), tag("Panel", cmd)


def app_subscriptions(model: AppModel):
    return tag("Panel", panel.subscriptions(model.panel))


app = Program(
    init=(AppModel(), NONE),
    update=app_update,
    subscriptions=app_subscriptions,
)
