"""The core, in Python, with every front-runner of the claim ledger at once.

- A route is a message constructor: the message class itself, or `at(Row, id)`
  for a keyed child. A command tree is frozen data, compared and hashed by
  value, and holds no closure.
- A leaf carries its reply type: `class RandomInt(CmdLeaf[int, "RandomInt"])`.
- A subscription is identified by its request plus its route.
- `dispatch` drains synchronously; a handler may return a cancel function;
  late replies are dropped.
- Fail-stop: an exception inside the loop stops it, is recorded, propagates to
  the caller, and is raised again on `__exit__`, outside any adapter's stack.
- An instance belongs to the thread that made it.
"""

import threading
from collections import deque
from collections.abc import Callable, Iterator, Mapping
from dataclasses import dataclass
from types import TracebackType
from typing import Any, Never, Self, cast, overload

type Reply[R] = Callable[[R], None]
type Cancel = Callable[[], object]  # `object`: asyncio.Task.cancel returns bool
type Route = tuple[Callable[[Any], object], ...]  # constructors, innermost first


class Cmd[M, L]:
    """A command tree that yields messages `M` from leaves `L`. Phantom, covariant."""


class Sub[M, L]:
    """A subscription tree. Disjoint from `Cmd`, so one cannot pass as the other."""


class CmdLeaf[R, D](Cmd[R, D]):
    """Base of an adapter's command: `R` is its reply, `D` names the class itself."""

    def reply_witness(self, reply: R) -> R:
        """Makes `R` invariant, so a handler replying the wrong type is refused."""
        return reply


class SubLeaf[R, D](Sub[R, D]):
    """Base of an adapter's subscription; as `CmdLeaf`."""

    def reply_witness(self, reply: R) -> R:
        return reply


@dataclass(frozen=True)
class Batch(Cmd[Never, Never], Sub[Never, Never]):
    of: tuple[object, ...]


NONE = Batch(())


@dataclass(frozen=True)
class Into(Cmd[Never, Never], Sub[Never, Never]):
    ctor: Callable[[Any], object]
    of: object


@dataclass(frozen=True)
class At[K, R, M]:
    """A keyed constructor: `At(Row, k)(r) == Row(k, r)`, held as data."""

    ctor: Callable[[K, R], M]
    key: K

    def __call__(self, value: R) -> M:
        return self.ctor(self.key, value)


def at[K, R, M](ctor: Callable[[K, R], M], key: K) -> At[K, R, M]:
    assert isinstance(ctor, type), ctor
    return At(ctor, key)


@overload
def batch[M, L](*of: Cmd[M, L]) -> Cmd[M, L]: ...
@overload
def batch[M, L](*of: Sub[M, L]) -> Sub[M, L]: ...
def batch(*of: object) -> object:
    return Batch(of)


@overload
def into[R, M, L](ctor: Callable[[R], M], of: Cmd[R, L]) -> Cmd[M, L]: ...
@overload
def into[R, M, L](ctor: Callable[[R], M], of: Sub[R, L]) -> Sub[M, L]: ...
def into(ctor: Callable[[Any], object], of: object) -> object:
    """Routes each reply `r` of `of` to `ctor(r)`. The checker sees a callable, so
    a lambda type-checks; only a class or an `at()` is accepted, here."""
    assert isinstance(ctor, type) or type(ctor) is At, ctor
    return of if of == NONE else Into(ctor, of)


type _Table = Mapping[type, Callable[[Any, Reply[Any]], Any]]


@dataclass(frozen=True)
class Handlers[C]:
    """Handlers for every command in `C` (contravariant); `a | b` combines (F10)."""

    table: _Table

    def accepts(self, cmd: C) -> None: ...

    def __or__[B](self, other: "Handlers[B]") -> "Handlers[C | B]":
        assert not self.table.keys() & other.table.keys(), (self, other)
        return Handlers({**self.table, **other.table})


@dataclass(frozen=True)
class Sources[S]:
    """As `Handlers`, for subscriptions."""

    table: _Table

    def accepts(self, sub: S) -> None: ...

    def __or__[B](self, other: "Sources[B]") -> "Sources[S | B]":
        assert not self.table.keys() & other.table.keys(), (self, other)
        return Sources({**self.table, **other.table})


def handler[R, D](
    cls: type[CmdLeaf[R, D]], fn: Callable[[D, Reply[R]], Cancel | None]
) -> Handlers[D]:
    return Handlers({cls: fn})


def source[R, D](
    cls: type[SubLeaf[R, D]], fn: Callable[[D, Reply[R]], Cancel]
) -> Sources[D]:
    return Sources({cls: fn})


@dataclass(frozen=True)
class Program[Model, Msg, C, S]:
    init: tuple[Model, Cmd[Msg, C]]
    update: Callable[[Msg, Model], tuple[Model, Cmd[Msg, C]]]
    subscriptions: Callable[[Model], Sub[Msg, S]]


@dataclass(frozen=True)
class Step[Model, Msg]:
    msg: Msg
    before: Model
    after: Model
    cmd: object


def leaves(node: object, route: Route = ()) -> Iterator[tuple[Route, object]]:
    """Flattens a command or subscription tree into (route, leaf), in order."""
    match node:
        case Batch(of):
            for x in of:
                yield from leaves(x, route)
        case Into(ctor, of):
            yield from leaves(of, (*route, ctor))
        case _:
            yield route[::-1], node


def _lookup(table: _Table, leaf: object) -> Callable[[Any, Reply[Any]], Any]:
    found = table.get(type(leaf))
    if found is None:
        raise LookupError(f"no interpreter for {type(leaf).__name__}")
    return found


class Loop[Model, Msg, C, S]:
    """A running program, and its handle: `with Loop(...) as h:`."""

    def __init__(
        self,
        program: Program[Model, Msg, C, S],
        handlers: Handlers[C],
        sources: Sources[S],
        render: Callable[[Model, Reply[Msg]], None] | None = None,
        observe: Callable[[Step[Model, Msg]], None] | None = None,
    ):
        self.program, self.handlers, self.sources = program, handlers, sources
        self.render, self.observe = render, observe
        self.model = program.init[0]
        self.error: BaseException | None = None
        self.stopped = self._draining = False
        self.inflight: set[Cancel] = set()
        self.live: dict[tuple[Route, object], Cancel] = {}
        self._queue: deque[Msg] = deque()
        self._owner = threading.get_ident()
        self._drain(lambda: self._perform(program.init[1]))

    def _route(self, route: Route) -> Reply[object]:
        def send(r: object) -> None:
            for ctor in route:
                r = ctor(r)
            self.dispatch(cast(Msg, r))

        return send

    def _perform(self, cmd: object) -> None:
        for route, leaf in leaves(cmd):
            self._perform_one(leaf, self._route(route))

    def _perform_one(self, leaf: object, send: Reply[object]) -> None:
        done = False
        cancel: Cancel | None = None  # a synchronous reply runs before assignment

        def reply(r: object) -> None:
            nonlocal done
            if done:  # a handler replies at most once
                return
            done = True
            if cancel:
                self.inflight.discard(cancel)
            send(r)

        cancel = _lookup(self.handlers.table, leaf)(leaf, reply)
        if cancel and not done:
            self.inflight.add(cancel)

    def _reconcile(self) -> None:
        want = dict.fromkeys(leaves(self.program.subscriptions(self.model)))
        for k in [k for k in self.live if k not in want]:
            self.live.pop(k)()
        for k in want:
            if k not in self.live:
                self.live[k] = self._start(*k)

    def _start(self, route: Route, leaf: object) -> Cancel:
        send, on = self._route(route), True

        def reply(r: object) -> None:
            if on:
                send(r)

        stop = _lookup(self.sources.table, leaf)(leaf, reply)

        def cancel() -> None:
            nonlocal on
            on = False
            stop()

        return cancel

    def _drain(self, first: Callable[[], None] | None = None) -> None:
        self._draining = True
        try:
            if first:
                first()
            while not self.stopped:
                while self._queue:
                    msg = self._queue.popleft()
                    before = self.model
                    self.model, cmd = self.program.update(msg, before)
                    if self.observe:
                        self.observe(Step(msg, before, self.model, cmd))
                    self._perform(cmd)
                if self.stopped:
                    return
                self._reconcile()
                if self._queue:  # a source replied while starting
                    continue
                if self.render:
                    self.render(self.model, self.dispatch)
                if not self._queue:
                    return
        except BaseException as e:
            self.error = self.error or e
            self.stop()
            raise
        finally:
            self._draining = False

    def _check_thread(self) -> None:
        if threading.get_ident() != self._owner:
            raise RuntimeError("called from a thread that does not own this loop")

    def dispatch(self, msg: Msg) -> None:
        self._check_thread()
        if self.stopped:
            return
        self._queue.append(msg)
        if not self._draining:
            self._drain()

    def stop(self) -> None:
        self._check_thread()
        if self.stopped:
            return
        self.stopped = True
        self._queue.clear()
        cancels = [*self.live.values(), *self.inflight]
        self.live.clear()
        self.inflight.clear()
        for cancel in cancels:
            cancel()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self,
        typ: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        self.stop()
        if self.error is not None and exc is not self.error:
            raise self.error
