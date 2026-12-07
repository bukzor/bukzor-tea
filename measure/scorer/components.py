"""A function's components: the pieces of its body that share no data.

The body's units are its statements at the top level, save those that say
nothing (a docstring, `pass`, `...`). A compound statement is one unit: its
header governs all it nests. A returned tuple display at the top level is
split, each element a unit standing as a `return` of that element alone; so is
a yielded one, when every yield is a tuple display (else a yield is one
output).

Two units are in one component when a chain of these joins them:

- Data: they mention the same local, read or written. A local is a parameter
  or a name bound in the function's own scope, not in a comprehension's or a
  nested function's. A nested function or lambda that reads a local mentions
  it.
- `self`: they mention the same attribute of `self`, read or written.
  `self.a` and `self.b` share nothing; a bare `self` is a local like any other.
- Governance: an earlier statement may leave the function (a `return` or
  `raise` outside a nested function), so whether the later one runs is the
  earlier one's condition.
- Output: they yield to the same output, the same element of a split yield.
  A return or raise needs no such rule: of two exits, the earlier governs the
  later.

A call whose result is dropped is an output of its own, so a unit that mentions
no local (`print("x")`) is a component alone. A global, a builtin, or another
definition of the package joins nothing: it is what the part names, not data
it carries.
"""

import ast
from collections.abc import Iterable, Iterator, Sequence

from .parts import Function

type Component = tuple[ast.stmt, ...]
"""A component's units in source order: statements, or a split element."""

_SCOPES = (
    ast.FunctionDef,
    ast.AsyncFunctionDef,
    ast.Lambda,
    ast.ClassDef,
    ast.ListComp,
    ast.SetComp,
    ast.DictComp,
    ast.GeneratorExp,
)
_GOVERNED = "<governed>"  # no identifier: a key no local can collide with


def components(function: Function) -> list[Component]:
    """The components of `function`'s body, ordered by their first unit."""
    local = _locals(function)
    split = _yields_split(function)
    root: dict[int, int] = {}
    owner: dict[str, int] = {}
    units: list[ast.stmt] = []
    governed = False
    for stmt in function.body:
        for unit, position in _units(stmt, split):
            i = len(units)
            units.append(unit)
            root[i] = i
            keys = _keys(unit, position, local, split)
            if governed:
                keys.add(_GOVERNED)
            for key in keys:
                _join(root, owner.setdefault(key, i), i)
        governed = governed or _may_leave(stmt)
        if governed:
            _ = owner.setdefault(_GOVERNED, len(units) - 1)
    grouped: dict[int, list[ast.stmt]] = {}
    for i, unit in enumerate(units):
        grouped.setdefault(_find(root, i), []).append(unit)
    return [tuple(group) for group in grouped.values()]


def _find(root: dict[int, int], i: int) -> int:
    while root[i] != i:
        i = root[i]
    return i


def _join(root: dict[int, int], i: int, j: int) -> None:
    root[_find(root, j)] = _find(root, i)


def scope_nodes(nodes: Iterable[ast.AST]) -> Iterator[ast.AST]:
    """`nodes` and their descendants, save the insides of a nested scope."""
    todo = list(nodes)
    while todo:
        node = todo.pop()
        yield node
        if not isinstance(node, _SCOPES):
            todo.extend(ast.iter_child_nodes(node))


def _locals(function: Function) -> frozenset[str]:
    args = function.args
    names = {
        arg.arg
        for arg in (*args.posonlyargs, *args.args, *args.kwonlyargs)
        + tuple(a for a in (args.vararg, args.kwarg) if a)
    }
    declared: set[str] = set()
    for node in scope_nodes(function.body):
        match node:
            case ast.Name(id=name, ctx=ast.Store() | ast.Del()):
                names.add(name)
            case (
                ast.FunctionDef(name=name)
                | ast.AsyncFunctionDef(name=name)
                | ast.ClassDef(name=name)
                | ast.ExceptHandler(name=str() as name)
                | ast.MatchAs(name=str() as name)
                | ast.MatchStar(name=str() as name)
                | ast.MatchMapping(rest=str() as name)
            ):
                names.add(name)
            case ast.alias(name=name, asname=asname):
                names.add(asname or name.partition(".")[0])
            case ast.Global(names=global_names) | ast.Nonlocal(names=global_names):
                declared.update(global_names)
            case _:
                pass
    return frozenset(names - declared)


def _display(node: ast.expr | None) -> Sequence[ast.expr] | None:
    """The elements of a tuple display, or None if `node` is no display."""
    match node:
        case ast.Tuple(elts=elts) if not any(isinstance(e, ast.Starred) for e in elts):
            return elts
        case _:
            return None


def _yields_split(function: Function) -> bool:
    return all(
        isinstance(node, ast.Yield) and _display(node.value) is not None
        for node in scope_nodes(function.body)
        if isinstance(node, ast.Yield | ast.YieldFrom)
    )


def _units(stmt: ast.stmt, split: bool) -> Iterator[tuple[ast.stmt, int | None]]:
    """The units of a top-level statement, each with its element's position if
    it is one of a split display."""
    match stmt:
        case ast.Pass() | ast.Expr(value=ast.Constant()):
            pass
        case ast.Return(value=value) if (elts := _display(value)) is not None:
            for i, elt in enumerate(elts):
                yield ast.copy_location(ast.Return(value=elt), stmt), i
        case ast.Expr(value=ast.Yield(value=value)) if (
            split and (elts := _display(value)) is not None
        ):
            for i, elt in enumerate(elts):
                yield ast.copy_location(ast.Expr(value=ast.Yield(value=elt)), stmt), i
        case _:
            yield stmt, None


def _keys(
    unit: ast.stmt, position: int | None, local: frozenset[str], split: bool
) -> set[str]:
    """What `unit` shares with any other unit that has one of the same keys."""
    keys: set[str] = set()
    of_self: set[int] = set()
    for node in ast.walk(unit):
        if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name):
            if node.value.id == "self":
                keys.add(f"self.{node.attr}")
                of_self.add(id(node.value))
    for node in ast.walk(unit):
        if isinstance(node, ast.Name) and node.id in local:
            if id(node) not in of_self:
                keys.add(node.id)
    for node in scope_nodes([unit]):
        match node:
            case ast.Yield(value=value) if split:
                if position is not None:
                    keys.add(f"yield[{position}]")
                else:
                    elts = _display(value) or ()
                    keys.update(f"yield[{i}]" for i in range(len(elts)))
            case ast.Yield() | ast.YieldFrom():
                keys.add("yield")
            case _:
                pass
    return keys


def _may_leave(stmt: ast.stmt) -> bool:
    return any(isinstance(node, ast.Return | ast.Raise) for node in scope_nodes([stmt]))
