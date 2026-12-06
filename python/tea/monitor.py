"""A monitor: a machine's calls, written as records while it is monitored. A
trace is a monitor's records; replaying one checks each against a machine.
"""

import json
from collections.abc import Callable, Generator, Iterable, Iterator, Mapping, Sequence
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass
from typing import Literal, TypeIs, override

from .machine import Holding, Machine, Next, Subscription
from .wire import Vocabulary, decode, encode, is_mapping, is_sequence, same

load_json: Callable[[str], object] = json.loads  # typed `object`, not `Any`
method: Callable[[object, str], Callable[..., object]] = getattr  # likewise

type Function = Literal["init", "update", "view", "subscriptions"]
"""A machine's function, by name."""


def is_function(name: object) -> TypeIs[Function]:
    return name in ("init", "update", "view", "subscriptions")


@dataclass(frozen=True)
class Record:
    """One call of a machine, seen by the monitor named `monitor`: the function
    called, its arguments, and its result.
    """

    monitor: str
    function: Function
    arguments: tuple[object, ...]
    result: object

    def as_json(self) -> str:
        return json.dumps(
            {
                "monitor": self.monitor,
                "function": self.function,
                "arguments": encode(self.arguments),
                "result": encode(self.result),
            }
        )

    @staticmethod
    def from_json(line: str, known: Vocabulary) -> "Record":
        """The record `line` writes; its values are built of `known` classes only."""
        data = load_json(line)
        assert is_mapping(data), data
        match data:
            case {
                "monitor": str(monitor),
                "function": function,
                "arguments": arguments,
                "result": result,
            } if is_function(function) and is_sequence(arguments):
                return Record(
                    monitor,
                    function,
                    tuple(decode(a, known) for a in arguments),
                    decode(result, known),
                )
            case _:
                raise AssertionError(data)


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
class Monitor[State, Message, View, Caused, Held: Subscription[object]](
    Holding[State, Message, View, Caused, Held]
):
    """`machine`, unchanged, under the name `name`. While `name` is monitored,
    each call of it is written to the sink as a record. That write is its one
    side effect: it changes no result.
    """

    name: str
    machine: Holding[State, Message, View, Caused, Held]

    @override
    def init(self) -> Next[State, Caused]:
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
    def subscriptions(self, state: State) -> Sequence[Held]:
        return self.record("subscriptions", (state,), self.machine.subscriptions(state))

    def record[Result](
        self, function: Function, arguments: tuple[object, ...], result: Result
    ) -> Result:
        """`result`, once its call is written to the sink, if `name` is monitored."""
        sink = SINKS.get({}).get(self.name)
        if sink is not None:
            sink(Record(self.name, function, arguments, result))
        return result


@dataclass(frozen=True)
class Divergence:
    """A record a machine does not reproduce, and the result it gave instead."""

    record: Record
    result: object


def replay[State, Message, View, Caused](
    machine: Machine[State, Message, View, Caused], records: Iterable[Record]
) -> Iterator[Divergence]:
    """Each of `records` that `machine` does not reproduce. Each is checked
    alone: the function, given the recorded arguments, gives the recorded result.
    """
    for record in records:
        result = method(machine, record.function)(*record.arguments)
        if not same(result, record.result):
            yield Divergence(record, result)
