from collections.abc import Iterable

from . import machine_test
from .loop import step
from .machine import Machine
from .machine_test import Counter, Tick
from .monitor import Divergence, Monitor, Record, monitoring, replay
from .wire import vocabulary


def records[State, Message, View, Caused](
    program: Machine[State, Message, View, Caused],
    events: Iterable[object],
    *names: str,
) -> list[Record]:
    """What the monitors named `names` record while `program` begins, and is
    given `events`.
    """
    records: list[Record] = []
    with monitoring(*names, into=records.append):
        state = program.init()
        for event in events:
            state, _ = step(program, state, event)
    return records


COUNTED = Record("counter", "update", (0, Tick(1)), (1, ()))
"""The counter, counting by one, at its first tick."""


class DescribeMonitor:
    def it_records_only_the_monitors_named(self):
        records: list[Record] = []
        with monitoring("b", into=records.append):
            _ = Monitor("a", Counter(by=1)).init()
            _ = Monitor("b", Counter(by=1)).init()

        assert [r.monitor for r in records] == ["b"]

    def it_writes_a_record_as_a_line_of_json_and_reads_it_back(self):
        line = COUNTED.as_json()

        assert line == (
            '{"monitor": "counter", "function": "update", '
            '"arguments": [0, {"Tick": {"n": 1}}], "result": [1, []]}'
        )
        assert Record.from_json(line, vocabulary(machine_test)) == COUNTED


class DescribeReplay:
    def it_names_each_call_the_machine_does_not_reproduce(self):
        program = Monitor("counter", Counter(by=1))
        trace = records(program, (Tick(1),), "counter")

        assert list(replay(Counter(by=1), trace)) == []
        assert list(replay(Counter(by=2), trace)) == [Divergence(COUNTED, (2, ()))]
