from . import fixtures
from .fixtures import Counter, Tick
from .monitor import Monitor, Showed, Updated
from .reference import Reference
from .testing import records
from .trace import Divergence, as_json, from_json, replay
from .wire import vocabulary


class DescribeTrace:
    def it_writes_a_record_as_a_line_of_json_and_reads_it_back(self):
        counted = Updated("counter", Tick(1), ())
        line = as_json(counted)

        assert line == (
            '{"Updated": {"monitor": "counter", "message": {"Tick": {"n": 1}}, '
            '"caused": []}}'
        )
        assert from_json(line, vocabulary(fixtures)) == counted


class DescribeReplay:
    def it_names_each_record_the_machine_does_not_reproduce(self):
        trace = records(Monitor("counter", Counter(by=1)), (Tick(1),), "counter")

        assert list(replay(Counter(by=1), trace)) == []
        assert list(replay(Counter(by=2), trace)) == [
            Divergence(Showed("counter", 1), 2)
        ]

    def it_replays_against_a_machine_that_keeps_its_state_otherwise(self):
        trace = records(Monitor("counter", Counter(by=1)), (Tick(1),), "counter")

        assert list(replay(Reference(Counter(by=1)), trace)) == []
