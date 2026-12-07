"""A trace: a monitor's records, each written as a line of JSON and read back;
and replaying one, which runs a machine through the records and checks it.
"""

import json
from collections.abc import Callable, Iterable, Iterator, Mapping
from dataclasses import dataclass

from .machine import Machine
from .monitor import Began, Held, Record, Showed, Updated
from .wire import Vocabulary, decode, encode, is_mapping, is_sequence, same

load_json: Callable[[str], object] = json.loads  # typed `object`, not `Any`
method: Callable[[object, str], Callable[..., object]] = getattr  # likewise

RECORDS: Mapping[str, Callable[..., Record]] = {
    kind.__name__: kind for kind in (Began, Updated, Showed, Held)
}
"""Each class of record, by its bare name."""


def as_json(record: Record) -> str:
    """`record`, as one line of JSON: as the wire writes any dataclass."""
    return json.dumps(encode(record))


def from_json(line: str, known: Vocabulary) -> Record:
    """The record `line` writes; the values it holds are built of `known`
    classes only.
    """
    data = load_json(line)
    assert is_mapping(data), data
    ((kind, fields),) = data.items()
    assert is_mapping(fields), data
    return RECORDS[kind](**{f: decode(v, known) for f, v in fields.items()})


@dataclass(frozen=True)
class Divergence:
    """A record a machine does not reproduce, and the result it gave instead."""

    record: Record
    result: object


def replay[State, Message, View, Caused](
    machine: Machine[State, Message, View, Caused], records: Iterable[Record]
) -> Iterator[Divergence]:
    """Each of `records` that `machine` does not reproduce.

    The records are a run, and `machine` is run through them: begun at each
    `Began`, and given each `Updated`'s message at the state it has reached.
    Each record is checked at that state: what it caused, showed or held. The
    state is the machine's own, never a record's.

    A divergence changes no state, so every record is checked. Past the first,
    the records may hold what this machine would not have been given (the
    result of a cause it did not cause), so later divergences may follow from
    the first.

    The values a trace holds are not typed as `machine`'s, so it is called
    untyped.
    """
    state: object = machine.init()
    for record in records:
        match record:
            case Began():
                state = machine.init()
                continue
            case Updated(_, message, recorded):
                next_state = method(machine, "update")(state, message)
                assert is_sequence(next_state), next_state
                state, result = next_state
            case Showed(_, recorded):
                result = method(machine, "view")(state)
            case Held(_, recorded):
                result = method(machine, "subscriptions")(state)
        if not same(result, recorded):
            yield Divergence(record, result)
