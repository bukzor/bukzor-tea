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

type _Flow = tuple[int, int]
"""Paths through code: those that continue past it, and those that exit in it."""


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
    taken or not; an `IfExp` is two. A nested function or class is one path:
    its body is its own.
    """
    continuing, exiting = _block(component)
    return continuing + exiting


def self_writes(component: Component) -> int:
    """What each case may give besides its exit: the attributes of `self` it
    assigns, the state it leaves for later calls."""
    return len({attr for attr, ctx in _of_self(component) if ctx != "load"})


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
    """Every column, and the composite: `paths × (1 + self_writes)` summed over
    the components, plus `names`."""
    parts = components(part.node)
    columns = {
        column.__name__: sum(column(component) for component in parts)
        for column in PER_COMPONENT
    } | {column.__name__: column(part) for column in PER_PART}
    score = sum(paths(c) * (1 + self_writes(c)) for c in parts) + names(part)
    return Row(part.qualname, columns, score)


def _walk(component: Component) -> Iterable[ast.AST]:
    return (node for unit in component for node in ast.walk(unit))


def _of_self(component: Component) -> Iterable[tuple[str, str]]:
    """Each mention of an attribute of `self`: its name, and `load` or
    `store` (a deletion stores)."""
    for node in _walk(component):
        match node:
            case ast.Attribute(value=ast.Name(id="self"), attr=attr, ctx=ast.Load()):
                yield attr, "load"
            case ast.Attribute(value=ast.Name(id="self"), attr=attr):
                yield attr, "store"
            case _:
                pass


def _then(first: _Flow, second: _Flow) -> _Flow:
    return first[0] * second[0], first[1] + first[0] * second[1]


def _either(*arms: _Flow) -> _Flow:
    return sum(arm[0] for arm in arms), sum(arm[1] for arm in arms)


def _block(stmts: Iterable[ast.stmt]) -> _Flow:
    return reduce(_then, map(_statement, stmts), (1, 0))


def _statement(stmt: ast.stmt) -> _Flow:
    """A statement's flow, each path doubled by each `IfExp` in its header."""
    header = [
        node
        for node in ast.iter_child_nodes(stmt)
        if not isinstance(node, ast.stmt | ast.match_case | ast.excepthandler)
    ]
    factor = 1 << sum(isinstance(node, ast.IfExp) for node in scope_nodes(header))
    continuing, exiting = _arms(stmt)
    return continuing * factor, exiting * factor


def _arms(stmt: ast.stmt) -> _Flow:
    match stmt:
        case ast.Return() | ast.Raise():
            return 0, 1
        case ast.If(body=body, orelse=orelse):
            return _either(_block(body), _block(orelse))
        case ast.Match(cases=cases):
            arms = [_block(case.body) for case in cases]
            if not any(_irrefutable(case) for case in cases):
                arms.append((1, 0))
            return _either(*arms)
        case ast.Try() | ast.TryStar():
            tried = _either(
                _block(stmt.body + stmt.orelse),
                *(_block(handler.body) for handler in stmt.handlers),
            )
            return _then(tried, _block(stmt.finalbody))
        case ast.For() | ast.AsyncFor() | ast.While():
            return _then(_either(_block(stmt.body), (1, 0)), _block(stmt.orelse))
        case ast.With() | ast.AsyncWith():
            return _block(stmt.body)
        case _:
            return 1, 0


def _irrefutable(case: ast.match_case) -> bool:
    return (
        case.guard is None
        and isinstance(case.pattern, ast.MatchAs)
        and (case.pattern.pattern is None)
    )
