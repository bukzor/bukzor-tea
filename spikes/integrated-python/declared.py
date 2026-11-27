"""Declared children over constructor tags, built on the core's public surface.

A parent names its children once, each by the message class that routes it:
`COUNTER = child(Counter, counter)`, or `ROWS = by_id(Row, counter, ids)` for a
keyed list. `parent(init, COUNTER, update=..., subscriptions=...)` writes every
route and derives the parent's message type as its own messages plus each
child's constructor. The parent's model is `Kept[Own]`: its own state, and each
child's model, read with `model.get(COUNTER)` and written with `model.set`.
"""

from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass, fields, replace
from typing import Any, Never, TypeIs, cast

from tea import NONE, Batch, Cmd, Program, Sub, at, into


class Child[CM, M, C, S]:
    """A declared child whose model is `CM`, routed to the parent's `M`.

    Its type parameters are phantoms, so declarations with different `M`
    combine as a union in `parent`."""

    def __init__(self, ctor: type, program: Program[Any, Any, Any, Any]) -> None:
        self.ctor, self.program = ctor, program


class Rows[CM, M, C, S](Child[Mapping[Any, CM], M, C, S]):
    """Children by key; the keys present are a function of the parent's own state."""

    def __init__(
        self, ctor: type, program: Program[Any, Any, Any, Any], ids: Callable[..., Any]
    ) -> None:
        super().__init__(ctor, program)
        self.ids = ids


def child[CM, CMsg, M, C, S](
    ctor: Callable[[CMsg], M], program: Program[CM, CMsg, C, S]
) -> Child[CM, M, C, S]:
    assert isinstance(ctor, type), ctor
    return Child(ctor, program)


def by_id[Own, K, CM, CMsg, M, C, S](
    ctor: Callable[[K, CMsg], M],
    program: Program[CM, CMsg, C, S],
    ids: Callable[[Own], Iterable[K]],
) -> Rows[CM, M, C, S]:
    assert isinstance(ctor, type), ctor
    return Rows(ctor, program, ids)


@dataclass(frozen=True)
class Kept[Own]:
    """A parent's model. Children are keyed by their constructor class (data)."""

    own: Own
    children: Mapping[type, object]

    def get[CM](self, c: Child[CM, Any, Any, Any]) -> CM:
        return cast(CM, self.children[c.ctor])

    def set[CM](self, c: Child[CM, Any, Any, Any], model: CM) -> "Kept[Own]":
        return replace(self, children={**self.children, c.ctor: model})


def _is_rows(c: object) -> TypeIs[Rows[Any, Any, Any, Any]]:
    return isinstance(c, Rows)


def _payload(msg: object) -> tuple[Any, ...]:
    return tuple(getattr(msg, f.name) for f in fields(cast(Any, msg)))


def _all(nodes: list[Any]) -> Any:
    """`batch`, minus `NONE`s, and a lone node unwrapped: so the parent's
    commands equal the ones a parent written by hand returns."""
    nodes = [n for n in nodes if n != NONE]
    return nodes[0] if len(nodes) == 1 else Batch(tuple(nodes))


def parent[Own, M, C, S, OM = Never, OC = Never, OS = Never](
    init: tuple[Own, Cmd[OM, OC]],
    *children: Child[Any, M, C, S],
    update: Callable[[OM, Kept[Own]], tuple[Kept[Own], Cmd[OM, OC]]] | None = None,
    subscriptions: Callable[[Kept[Own]], Sub[OM, OS]] | None = None,
) -> Program[Kept[Own], OM | M, OC | C, OS | S]:
    by_ctor: dict[type, Child[Any, Any, Any, Any]] = {c.ctor: c for c in children}
    assert len(by_ctor) == len(children), children
    rows = [c for c in children if _is_rows(c)]

    def reconcile(model: Kept[Own], cmds: list[Cmd[Any, Any]]) -> Kept[Own]:
        for c in rows:
            before = model.get(c)
            after = {
                k: before[k] if k in before else c.program.init[0]
                for k in c.ids(model.own)
            }
            cmds += [
                into(at(c.ctor, k), c.program.init[1]) for k in after if k not in before
            ]
            model = model.set(c, after)
        return model

    def update_(msg: Any, model: Kept[Own]) -> tuple[Kept[Own], Cmd[Any, Any]]:
        c = by_ctor.get(msg.__class__)
        if c is None:
            assert update, msg
            model, cmd = update(msg, model)
            cmds = [cmd]
            return reconcile(model, cmds), _all(cmds)
        elif _is_rows(c):
            key, inner = _payload(msg)
            models = model.get(c)
            if key not in models:  # a late message for a dropped row
                return model, NONE
            m, cmd = c.program.update(inner, models[key])
            return model.set(c, {**models, key: m}), into(at(c.ctor, key), cmd)
        else:
            (inner,) = _payload(msg)
            m, cmd = c.program.update(inner, model.get(c))
            return model.set(c, m), into(c.ctor, cmd)

    def subscriptions_(model: Kept[Own]) -> Sub[Any, Any]:
        subs = [subscriptions(model)] if subscriptions else []
        for c in children:
            if _is_rows(c):
                subs += [
                    into(at(c.ctor, k), c.program.subscriptions(m))
                    for k, m in model.get(c).items()
                ]
            else:
                subs.append(into(c.ctor, c.program.subscriptions(model.get(c))))
        return _all(subs)

    own, own_cmd = init
    flat = [c for c in children if not _is_rows(c)]
    cmds: list[Cmd[Any, Any]] = [
        own_cmd,
        *(into(c.ctor, c.program.init[1]) for c in flat),
    ]
    model0 = reconcile(
        Kept(
            own,
            {c.ctor: c.program.init[0] for c in flat}
            | {c.ctor: dict[Any, object]() for c in rows},
        ),
        cmds,
    )
    return Program((model0, _all(cmds)), update_, subscriptions_)
