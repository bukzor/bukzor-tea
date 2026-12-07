"""A trace: a monitor's records, each written as a line of JSON and read back;
and replaying one, which checks each record against a machine.
"""

import json
from collections.abc import Callable, Iterable, Iterator
from dataclasses import dataclass
from typing import TypeIs

from .machine import Machine
from .monitor import Function, Record
from .wire import Vocabulary, decode, encode, is_mapping, is_sequence, same

load_json: Callable[[str], object] = json.loads  # typed `object`, not `Any`
method: Callable[[object, str], Callable[..., object]] = getattr  # likewise


def is_function(name: object) -> TypeIs[Function]:
    return name in ("init", "update", "view", "subscriptions")


def as_json(record: Record) -> str:
    """`record`, as one line of JSON."""
    return json.dumps(
        {
            "monitor": record.monitor,
            "function": record.function,
            "arguments": encode(record.arguments),
            "result": encode(record.result),
        }
    )


def from_json(line: str, known: Vocabulary) -> Record:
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
