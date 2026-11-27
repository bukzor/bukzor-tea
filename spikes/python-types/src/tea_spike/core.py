"""The surface shared by all three routing shapes.

`Cmd[M, L]` is a tree of leaf commands whose union is `L` and which, once
performed, yields messages of type `M`. Both parameters are covariant, so a
`Cmd[Stepped, RandomInt]` is a `Cmd[Msg, RandomInt | Other]`. The shapes differ
only in the routing node (`first_order.Tag`, `elm_style.Mapped`,
`ctor_tag.Into`); every one of them changes `M` and leaves `L` alone, so no
type ever has to dig leaves out of nested wrappers.

Every node is a frozen dataclass: equality, hashing and pickling come from the
standard library.
"""

from collections.abc import Callable, Mapping
from dataclasses import dataclass
from typing import Never, cast, overload

type Reply[R] = Callable[[R], None]
type Cancel = Callable[[], None]


class Cmd[M, L]:
    """A command tree. `M` and `L` are phantoms (inferred covariant)."""


class Sub[M, L]:
    """A subscription tree. Disjoint from `Cmd`, so one cannot pass as the other."""


class CmdLeaf[R, D](Cmd[R, D]):
    """Base of an adapter's command. `R` is its reply; `D` names the class itself.

    `class RandomInt(CmdLeaf[int, "RandomInt"])` makes every `RandomInt` a
    `Cmd[int, RandomInt]`, so the reply type rides on the value (hypothesis 4)
    and no lifting function is needed.
    """

    def reply_witness(self, reply: R) -> R:
        """Makes `R` invariant. Covariant, it would let `handler` solve `R` as a
        wider union and accept a handler that replies with the wrong type."""
        return reply


class SubLeaf[R, D](Sub[R, D]):
    """Base of an adapter's subscription; as `CmdLeaf`."""

    def reply_witness(self, reply: R) -> R:
        return reply


class Route[M, L](Cmd[M, L], Sub[M, L]):
    """A routing node: performing `child()` and passing each reply through `wrap`."""

    def child(self) -> object:
        raise NotImplementedError

    def wrap(self, value: object) -> M:
        raise NotImplementedError


@dataclass(frozen=True)
class Batch[M, L](Cmd[M, L], Sub[M, L]):
    of: tuple[object, ...]


NONE: Batch[Never, Never] = Batch(())


@overload
def batch[M, L](*of: Cmd[M, L]) -> Cmd[M, L]: ...
@overload
def batch[M, L](*of: Sub[M, L]) -> Sub[M, L]: ...
def batch(*of: object) -> object:
    return Batch[object, object](of)


@dataclass(frozen=True)
class Handlers[C]:
    """A set of handlers that can perform any command in `C` (contravariant).

    A set for a narrower union than the program emits is rejected at `run`;
    `a | b` combines sets from two adapters (F10).
    """

    table: Mapping[type, Callable[[object, Reply[object]], Cancel | None]]

    def perform(self, cmd: C, reply: Reply[object]) -> Cancel | None:
        return self.table[type(cmd)](cmd, reply)

    def __or__[B](self, other: "Handlers[B]") -> "Handlers[C | B]":
        assert not self.table.keys() & other.table.keys(), (self, other)
        return Handlers({**self.table, **other.table})


@dataclass(frozen=True)
class Sources[S]:
    """As `Handlers`, for subscriptions."""

    table: Mapping[type, Callable[[object, Reply[object]], Cancel]]

    def start(self, sub: S, reply: Reply[object]) -> Cancel:
        return self.table[type(sub)](sub, reply)

    def __or__[B](self, other: "Sources[B]") -> "Sources[S | B]":
        assert not self.table.keys() & other.table.keys(), (self, other)
        return Sources({**self.table, **other.table})


def handler[R, D](
    cls: type[CmdLeaf[R, D]], fn: Callable[[D, Reply[R]], Cancel | None]
) -> Handlers[D]:
    return Handlers({cls: cast(Callable[[object, Reply[object]], Cancel | None], fn)})


def source[R, D](
    cls: type[SubLeaf[R, D]], fn: Callable[[D, Reply[R]], Cancel]
) -> Sources[D]:
    return Sources({cls: cast(Callable[[object, Reply[object]], Cancel], fn)})


@dataclass(frozen=True)
class Program[Model, Msg, C, S]:
    init: tuple[Model, Cmd[Msg, C]]
    update: Callable[[Msg, Model], tuple[Model, Cmd[Msg, C]]]
    subscriptions: Callable[[Model], Sub[Msg, S]]


@dataclass(frozen=True)
class Handle[Msg]:
    dispatch: Callable[[Msg], None]
    stop: Cancel


def run[Model, Msg, C, S](
    program: Program[Model, Msg, C, S],
    handlers: Handlers[C],
    sources: Sources[S],
) -> Handle[Msg]:
    """Declared only: the loop is `python-loop`'s subject."""
    raise NotImplementedError((program, handlers, sources))


def perform[M, C](cmd: Cmd[M, C], handlers: Handlers[C]) -> list[M]:
    """Test interpreter: the messages `cmd` yields under synchronous handlers."""
    out: list[object] = []

    def walk(node: object, wrap: Callable[[object], object]) -> None:
        match node:
            case Batch():
                for child in cast(Batch[object, object], node).of:
                    walk(child, wrap)
            case Route():
                route = cast(Route[object, object], node)
                walk(route.child(), lambda v: wrap(route.wrap(v)))
            case _:
                handlers.perform(cast(C, node), lambda r: out.append(wrap(r)))

    walk(cmd, lambda v: v)
    return cast(list[M], out)
