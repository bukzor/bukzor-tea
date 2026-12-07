"""The columns of a part's row, and the composite: the model in `../README.md`.

A column is a function of a component, summed over the part's components, or
of the whole part. Each stands in for one quantity of the model and may be
replaced by a better approximation alone.
"""

import ast
from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass
from functools import reduce

from .components import Component, components, scope_nodes
from .parts import Part

type _Paths = tuple[int, int]
"""Some paths: how many, and the sum over them of the attributes of `self` each
assigns. Paths in sequence multiply, and alternatives add, like a semiring."""


@dataclass(frozen=True)
class _Flow:
    """Paths through code, by where they go next: on past it, out of the part
    (`return`, `raise`), or out of the loop body around it (`continue`,
    `break`)."""

    going: _Paths = (0, 0)
    exiting: _Paths = (0, 0)
    leaving: _Paths = (0, 0)


@dataclass(frozen=True)
class Row:
    """A part's score: each column's value, summed over its components where
    the column is per component, by the column function's name; and the
    composite."""

    qualname: str
    columns: Mapping[str, int]
    score: int


def paths(component: Component) -> int:
    """The cases the component tells apart: its paths, counted acyclically.

    Branches in sequence that both continue multiply; an exit adds the paths
    that reach it; an `if`, `match` or `try` adds its arms (a missing `else`,
    or no irrefutable case, is one arm that continues); a loop is its body
    taken or not, where a `continue` or `break` adds like an exit and then
    continues past the loop; an `IfExp` is two. A nested function or class is
    one path: its body is its own.
    """
    flow = _block(component)
    return flow.going[0] + flow.exiting[0]


def self_writes(component: Component) -> int:
    """What its cases may give besides their exits: summed over its paths, the
    attributes of `self` each path assigns, the state it leaves for later calls.
    An attribute assigned by two statements on one path counts twice."""
    flow = _block(component)
    return flow.going[1] + flow.exiting[1]


def branches(component: Component) -> int:
    """Where it tells its inputs apart (calibration only): `if`, `IfExp`,
    `match` arms, handlers, comprehension filters, `isinstance`."""
    count = 0
    for node in _walk(component):
        match node:
            case ast.If() | ast.IfExp() | ast.match_case() | ast.ExceptHandler():
                count += 1
            case ast.comprehension(ifs=ifs):
                count += len(ifs)
            case ast.Call(func=ast.Name(id="isinstance")):
                count += 1
            case _:
                pass
    return count


def objects(component: Component) -> int:
    """Inputs it may tell apart without limit (calibration only): its mentions
    of `object`."""
    return sum(
        isinstance(node, ast.Name) and node.id == "object" for node in _walk(component)
    )


def self_reads(component: Component) -> int:
    """State it tells apart (calibration only): the attributes of `self` it
    reads."""
    return len({attr for attr, ctx in _of_self(component) if ctx == "load"})


def names(part: Part) -> int:
    """The interfaces a reader of the part must resolve: the package's
    definitions it names directly."""
    return len(part.names)


PER_COMPONENT: tuple[Callable[[Component], int], ...] = (
    paths,
    self_writes,
    branches,
    objects,
    self_reads,
)
PER_PART: tuple[Callable[[Part], int], ...] = (names,)


def row(part: Part) -> Row:
    """Every column, and the composite: `paths + self_writes` summed over the
    components, plus `names`."""
    parts = components(part.node)
    columns = {
        column.__name__: sum(column(component) for component in parts)
        for column in PER_COMPONENT
    } | {column.__name__: column(part) for column in PER_PART}
    score = sum(paths(c) + self_writes(c) for c in parts) + names(part)
    return Row(part.qualname, columns, score)


def _walk(component: Component) -> Iterable[ast.AST]:
    return (node for unit in component for node in ast.walk(unit))


def _of_self(component: Component) -> Iterable[tuple[str, str]]:
    """Each mention of an attribute of `self`: its name, and `load` or
    `store` (a deletion stores)."""
    return _of_self_in(_walk(component))


def _of_self_in(nodes: Iterable[ast.AST]) -> Iterable[tuple[str, str]]:
    for node in nodes:
        match node:
            case ast.Attribute(value=ast.Name(id="self"), attr=attr, ctx=ast.Load()):
                yield attr, "load"
            case ast.Attribute(value=ast.Name(id="self"), attr=attr):
                yield attr, "store"
            case _:
                pass


def _times(first: _Paths, second: _Paths) -> _Paths:
    return first[0] * second[0], first[0] * second[1] + first[1] * second[0]


def _plus(*some: _Paths) -> _Paths:
    return sum(paths[0] for paths in some), sum(paths[1] for paths in some)


def _then(first: _Flow, second: _Flow) -> _Flow:
    return _Flow(
        _times(first.going, second.going),
        _plus(first.exiting, _times(first.going, second.exiting)),
        _plus(first.leaving, _times(first.going, second.leaving)),
    )


def _either(*arms: _Flow) -> _Flow:
    return _Flow(
        _plus(*(arm.going for arm in arms)),
        _plus(*(arm.exiting for arm in arms)),
        _plus(*(arm.leaving for arm in arms)),
    )


_THROUGH = _Flow(going=(1, 0))


def _block(stmts: Iterable[ast.stmt]) -> _Flow:
    return reduce(_then, map(_statement, stmts), _THROUGH)


def _statement(stmt: ast.stmt) -> _Flow:
    """A statement's flow, each path doubled by each `IfExp` in its header, and
    weighted by the attributes of `self` its header assigns."""
    header = list(
        scope_nodes(
            node
            for node in ast.iter_child_nodes(stmt)
            if not isinstance(node, ast.stmt | ast.match_case | ast.excepthandler)
        )
    )
    factor = 1 << sum(isinstance(node, ast.IfExp) for node in header)
    writes = len({attr for attr, ctx in _of_self_in(header) if ctx != "load"})
    return _then(_Flow(going=(factor, factor * writes)), _arms(stmt))


def _arms(stmt: ast.stmt) -> _Flow:
    match stmt:
        case ast.Return() | ast.Raise():
            return _Flow(exiting=(1, 0))
        case ast.Continue() | ast.Break():
            return _Flow(leaving=(1, 0))
        case ast.If(body=body, orelse=orelse):
            return _either(_block(body), _block(orelse))
        case ast.Match(cases=cases):
            arms = [_block(case.body) for case in cases]
            if not any(_irrefutable(case) for case in cases):
                arms.append(_THROUGH)
            return _either(*arms)
        case ast.Try() | ast.TryStar():
            tried = _either(
                _block(stmt.body + stmt.orelse),
                *(_block(handler.body) for handler in stmt.handlers),
            )
            return _then(tried, _block(stmt.finalbody))
        case ast.For() | ast.AsyncFor() | ast.While():
            body = _block(stmt.body)
            taken = _Flow(_plus(body.going, body.leaving), body.exiting)
            return _then(_either(taken, _THROUGH), _block(stmt.orelse))
        case ast.With() | ast.AsyncWith():
            return _block(stmt.body)
        case _:
            return _THROUGH


def _irrefutable(case: ast.match_case) -> bool:
    return (
        case.guard is None
        and isinstance(case.pattern, ast.MatchAs)
        and (case.pattern.pattern is None)
    )
