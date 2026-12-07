"""A monitor: a machine's calls, written as records while it is monitored.
Writing records down and replaying them is `trace.py`'s.

A record holds what a call was handed and gave, but never the machine's state:
so a machine that behaves the same, its state kept otherwise, replays the same.
"""

from collections.abc import Callable, Generator, Mapping, Sequence
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass
from typing import TypeVar, override

from .machine import Machine, Next, Subscription


@dataclass(frozen=True)
class Began:
    """The machine monitored as `monitor` began: `init` was called."""

    monitor: str


@dataclass(frozen=True)
class Updated:
    """The machine monitored as `monitor` was given `message`, and caused
    `caused`.
    """

    monitor: str
    message: object
    caused: Sequence[object]


@dataclass(frozen=True)
class Showed:
    """The machine monitored as `monitor` showed `view`."""

    monitor: str
    view: object


@dataclass(frozen=True)
class Held:
    """The machine monitored as `monitor` held `subscriptions`."""

    monitor: str
    subscriptions: Sequence[object]


type Record = Began | Updated | Showed | Held
"""One call of a machine: of `init`, `update`, `view` or `subscriptions`."""

type Sink = Callable[[Record], None]

SINKS: ContextVar[Mapping[str, Sink]] = ContextVar("SINKS")
"""Each monitored name, and the sink its records are written to."""


@contextmanager
def monitoring(*names: str, into: Sink) -> Generator[None]:
    """While this lasts, the monitors named `names` write their records `into`
    the sink, and no other monitor writes.
    """
    token = SINKS.set(dict.fromkeys(names, into))
    try:
        yield
    finally:
        SINKS.reset(token)


State = TypeVar("State")
Message = TypeVar("Message", contravariant=True)
View = TypeVar("View", covariant=True)
Caused = TypeVar("Caused", covariant=True)
"""A monitor's parameters vary as its machine's. Declared, not inferred: pyright
infers a dataclass's own parameters invariant from Python 3.13 on, counting
`__replace__`'s.
"""


@dataclass(frozen=True)
class Monitor(Machine[State, Message, View, Caused]):
    """`machine`, unchanged, under the name `name`. While `name` is monitored,
    each call of it is written to the sink as a record. That write is its one
    side effect: it changes no result.
    """

    name: str
    machine: Machine[State, Message, View, Caused]

    @override
    def init(self) -> State:
        state = self.machine.init()
        self.write(Began(self.name))
        return state

    @override
    def update(self, state: State, message: Message) -> Next[State, Caused]:
        state, caused = self.machine.update(state, message)
        self.write(Updated(self.name, message, caused))
        return state, caused

    @override
    def view(self, state: State) -> View:
        view = self.machine.view(state)
        self.write(Showed(self.name, view))
        return view

    @override
    def subscriptions(self, state: State) -> Sequence[Subscription[Message]]:
        subscriptions = self.machine.subscriptions(state)
        self.write(Held(self.name, subscriptions))
        return subscriptions

    def write(self, record: Record) -> None:
        """Write `record` to the sink, if `name` is monitored."""
        sink = SINKS.get({}).get(self.name)
        if sink is not None:
            sink(record)
