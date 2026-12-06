from collections.abc import Iterable

from tea import machine_test, tea
from tea.machine_test import Counter, Tick


def records[State, Message, View, Caused](
    program: tea.Machine[State, Message, View, Caused],
    events: Iterable[object],
    *names: str,
) -> list[tea.Record]:
    """What the monitors named `names` record while `program` is given `events`."""
    records: list[tea.Record] = []
    with tea.monitoring(*names, into=records.append):
        state = tea.UNSTARTED
        for event in events:
            state, _ = tea.step(program, state, event)
    return records


COUNTED = tea.Record("counter", "update", (0, Tick(1)), (1, ()))
"""The counter, counting by one, at its first tick."""


class DescribeMonitor:
    def it_records_only_the_monitors_named(self):
        records: list[tea.Record] = []
        with tea.monitoring("b", into=records.append):
            _ = tea.Monitor("a", Counter(by=1)).init()
            _ = tea.Monitor("b", Counter(by=1)).init()

        assert [r.monitor for r in records] == ["b"]

    def it_writes_a_record_as_a_line_of_json_and_reads_it_back(self):
        line = COUNTED.as_json()

        assert line == (
            '{"monitor": "counter", "function": "update", '
            '"arguments": [0, {"Tick": {"n": 1}}], "result": [1, []]}'
        )
        assert tea.Record.from_json(line, tea.vocabulary(machine_test)) == COUNTED


class DescribeReplay:
    def it_names_each_call_the_machine_does_not_reproduce(self):
        program = tea.Monitor("counter", Counter(by=1))
        trace = records(program, (None, Tick(1)), "counter")

        assert list(tea.replay(Counter(by=1), trace)) == []
        assert list(tea.replay(Counter(by=2), trace)) == [
            tea.Divergence(COUNTED, (2, ()))
        ]
