"""Acceptance program 1 with declared children, plus a pair and a keyed list.

The counter is `program1.counter`, unchanged: a leaf reply still needs one
`into` in the program that asks.
"""

from dataclasses import dataclass, replace

from adapters import Key, Keydown, RandomInt
from declared import Kept, by_id, child, parent
from program1 import CounterMsg, counter
from tea import NONE, Program, into

# --- panel: one counter and a reset key; no `into(Counter, ...)` anywhere --


@dataclass(frozen=True)
class Counter:
    msg: CounterMsg


@dataclass(frozen=True)
class Reset:
    key: Key


COUNTER = child(Counter, counter)


def panel_update(msg: Reset, model: Kept[None]):
    match msg:
        case Reset(Key("Escape")):
            return model.set(COUNTER, counter.init[0]), NONE
        case Reset():
            return model, NONE


def panel_subscriptions(model: Kept[None]):
    return into(Reset, Keydown())


panel = parent(
    (None, NONE), COUNTER, update=panel_update, subscriptions=panel_subscriptions
)

# --- app: one panel, nothing of its own ------------------------------------


@dataclass(frozen=True)
class Panel:
    msg: Counter | Reset


PANEL = child(Panel, panel)
app = parent((None, NONE), PANEL)

# --- two counters ------------------------------------------------------------


@dataclass(frozen=True)
class Left:
    msg: CounterMsg


@dataclass(frozen=True)
class Right:
    msg: CounterMsg


pair = parent((None, NONE), child(Left, counter), child(Right, counter))

# --- a keyed list: the own state lists the ids; rows start and drop to match -


@dataclass(frozen=True)
class Row:
    id: int
    msg: CounterMsg


@dataclass(frozen=True)
class Add:
    pass


@dataclass(frozen=True)
class Remove:
    id: int


@dataclass(frozen=True)
class ListOwn:
    next: int = 0
    ids: tuple[int, ...] = ()


def row_ids(own: ListOwn) -> tuple[int, ...]:
    return own.ids


ROWS = by_id(Row, counter, row_ids)


def list_update(msg: Add | Remove, model: Kept[ListOwn]):
    own = model.own
    match msg:
        case Add():
            own = ListOwn(own.next + 1, (*own.ids, own.next))
        case Remove(id):
            own = replace(own, ids=tuple(i for i in own.ids if i != id))
    return replace(model, own=own), NONE


# Annotated: no own message is routed anywhere, so pyright would solve the own
# message type from `NONE` as `Never` and drop `Add | Remove` from the union.
rows: Program[Kept[ListOwn], Row | Add | Remove, RandomInt, Keydown] = parent(
    (ListOwn(), NONE), ROWS, update=list_update
)
