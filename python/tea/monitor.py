"""A monitor: a machine's calls, written as records while it is monitored.
Writing records down and replaying them is `trace.py`'s.
"""

from collections.abc import Callable, Generator, Mapping, Sequence
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass
from typing import Literal, override

from .machine import Machine, Next, Subscription

type Function = Literal["init", "update", "view", "subscriptions"]
"""A machine's function, by name."""


@dataclass(frozen=True)
class Record:
    """One call of a machine, seen by the monitor named `monitor`: the function
    called, its arguments, and its result.
    """

    monitor: str
    function: Function
    arguments: tuple[object, ...]
    result: object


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


@dataclass(frozen=True)
class Monitor[State, Message, View, Caused](Machine[State, Message, View, Caused]):
    """`machine`, unchanged, under the name `name`. While `name` is monitored,
    each call of it is written to the sink as a record. That write is its one
    side effect: it changes no result.
    """

    name: str
    machine: Machine[State, Message, View, Caused]

    @override
    def init(self) -> State:
        return self.record("init", (), self.machine.init())

    @override
    def update(self, state: State, message: Message) -> Next[State, Caused]:
        return self.record(
            "update", (state, message), self.machine.update(state, message)
        )

    @override
    def view(self, state: State) -> View:
        return self.record("view", (state,), self.machine.view(state))

    @override
    def subscriptions(self, state: State) -> Sequence[Subscription[Message]]:
        return self.record("subscriptions", (state,), self.machine.subscriptions(state))

    def record[Result](
        self, function: Function, arguments: tuple[object, ...], result: Result
    ) -> Result:
        """`result`, once its call is written to the sink, if `name` is monitored."""
        sink = SINKS.get({}).get(self.name)
        if sink is not None:
            sink(Record(self.name, function, arguments, result))
        return result
