"""Runtime loop for the first-order branch of D1, in Python.

Commands and subscriptions are frozen dataclasses, routed to their interpreter
by class. A reply reaches the program through `Tag` wrappers. Types are
deliberately loose; the type-level design is another spike's.

The loop is a plain synchronous object owned by one thread. It knows nothing
about asyncio: an adapter whose work finishes elsewhere marshals its reply
back to the owning thread.
"""

import threading
from collections import deque
from collections.abc import Callable, Iterator, Mapping
from dataclasses import dataclass
from types import TracebackType
from typing import Any, Self

type Reply = Callable[[object], None]
type Cancel = Callable[[], object]  # `object`: asyncio.Task.cancel returns bool
type Handler = Callable[[Any, Reply], Cancel | None]
type Source = Callable[[Any, Reply], Cancel]
type Leaf = tuple[tuple[str, ...], object]  # (tags innermost first, descriptor)


@dataclass(frozen=True)
class Batch:
    items: tuple[object, ...]


def batch(*items: object) -> Batch:
    return Batch(items)


NONE = Batch(())


@dataclass(frozen=True)
class Tag:
    """The data form of `lambda x: Tagged(tag, x)`."""

    tag: str
    inner: object


@dataclass(frozen=True)
class Tagged:
    tag: str
    value: object


@dataclass(frozen=True)
class Program[M]:
    init: tuple[M, object]
    update: Callable[[Any, M], tuple[M, object]]
    subscriptions: Callable[[M], object]


@dataclass(frozen=True)
class Step[M]:
    msg: object
    before: M
    after: M
    cmd: object


def leaves(d: object, tags: tuple[str, ...] = ()) -> Iterator[Leaf]:
    """Flattens a command or subscription tree into its leaves, in order."""
    match d:
        case Batch(items):
            for x in items:
                yield from leaves(x, tags)
        case Tag(tag, inner):
            yield from leaves(inner, (tag, *tags))
        case _:
            yield tags, d


def lookup[T](table: Mapping[type, T], desc: object) -> T:
    found = table.get(type(desc))
    if found is None:
        raise LookupError(f"no interpreter for {type(desc).__name__}")
    return found


class Loop[M]:
    """A running program. Fail-stop: any exception inside the loop stops it,
    is re-raised to whoever called in, and is re-raised again on `__exit__`,
    so an adapter that swallows it cannot hide it."""

    def __init__(
        self,
        program: Program[M],
        handlers: Mapping[type, Handler],
        sources: Mapping[type, Source],
        render: Callable[[M, Reply], None] | None = None,
        observe: Callable[[Step[M]], None] | None = None,
    ):
        self.program, self.handlers, self.sources = program, handlers, sources
        self.render, self.observe = render, observe
        self.model = program.init[0]
        self.error: BaseException | None = None
        self.inflight: set[Cancel] = set()
        self.live: dict[Leaf, Cancel] = {}
        self._queue: deque[object] = deque()
        self._draining = self._stopped = False
        self._owner = threading.get_ident()
        self._drain(lambda: self._perform(program.init[1]))

    def _route(self, tags: tuple[str, ...]) -> Reply:
        def send(r: object) -> None:
            for t in tags:
                r = Tagged(t, r)
            self.dispatch(r)

        return send

    def _perform(self, cmd: object) -> None:
        for tags, desc in leaves(cmd):
            self._perform_one(desc, self._route(tags))

    def _perform_one(self, desc: object, send: Reply) -> None:
        done = False
        cancel: Cancel | None = None  # a synchronous reply runs before this is assigned

        def reply(r: object) -> None:
            nonlocal done
            if done:  # a handler replies at most once
                return
            done = True
            if cancel:
                self.inflight.discard(cancel)
            send(r)

        cancel = lookup(self.handlers, desc)(desc, reply)
        if cancel and not done:
            self.inflight.add(cancel)

    def _reconcile(self) -> None:
        want = dict.fromkeys(leaves(self.program.subscriptions(self.model)))
        for k in [k for k in self.live if k not in want]:
            self.live.pop(k)()
        for k in want:
            if k not in self.live:
                self.live[k] = self._start(*k)

    def _start(self, tags: tuple[str, ...], desc: object) -> Cancel:
        send, on = self._route(tags), True

        def reply(r: object) -> None:
            if on:
                send(r)

        stop = lookup(self.sources, desc)(desc, reply)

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
            while True:
                while self._queue:
                    msg = self._queue.popleft()
                    before = self.model
                    self.model, cmd = self.program.update(msg, before)
                    if self.observe:
                        self.observe(Step(msg, before, self.model, cmd))
                    self._perform(cmd)
                if self._stopped:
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

    def dispatch(self, msg: object) -> None:
        self._check_thread()
        if self._stopped:
            return
        self._queue.append(msg)
        if not self._draining:
            self._drain()

    def stop(self) -> None:
        self._check_thread()
        if self._stopped:
            return
        self._stopped = True
        self._queue.clear()
        live, inflight = list(self.live.values()), list(self.inflight)
        self.live.clear()
        self.inflight.clear()
        for cancel in live + inflight:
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
