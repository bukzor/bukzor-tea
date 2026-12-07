from . import fixtures
from .fixtures import Counter, Tick
from .monitor import Monitor, Record
from .testing import records
from .trace import Divergence, as_json, from_json, replay
from .wire import vocabulary

COUNTED = Record("counter", "update", (0, Tick(1)), (1, ()))
"""The counter, counting by one, at its first tick."""


class DescribeTrace:
    def it_writes_a_record_as_a_line_of_json_and_reads_it_back(self):
        line = as_json(COUNTED)

        assert line == (
            '{"monitor": "counter", "function": "update", '
            '"arguments": [0, {"Tick": {"n": 1}}], "result": [1, []]}'
        )
        assert from_json(line, vocabulary(fixtures)) == COUNTED


class DescribeReplay:
    def it_names_each_call_the_machine_does_not_reproduce(self):
        program = Monitor("counter", Counter(by=1))
        trace = records(program, (Tick(1),), "counter")

        assert list(replay(Counter(by=1), trace)) == []
        assert list(replay(Counter(by=2), trace)) == [Divergence(COUNTED, (2, ()))]
