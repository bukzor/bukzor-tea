from collections.abc import Sequence
from dataclasses import dataclass
from typing import override

import pytest

from ..core import fixtures
from ..core.fixtures import Counter, Tick
from ..core.machine import Each, Machine, Next
from ..host.testing import records
from .monitor import Monitor, Showed, Updated
from .trace import Divergence, as_json, from_json, replay
from .wire import vocabulary


@dataclass(frozen=True)
class Tally(Machine[tuple[Tick, ...], Tick, int]):
    """It counts ticks one at a time, as `Counter(by=1)` does, but keeps each
    tick. Its view is the count.
    """

    @override
    def init(self) -> tuple[Tick, ...]:
        return ()

    @override
    def update(self, ticks: tuple[Tick, ...], tick: Tick) -> Next[tuple[Tick, ...]]:
        return (*ticks, tick), ()

    @override
    def subscriptions(self, ticks: tuple[Tick, ...]) -> Sequence[Each[Tick]]:
        return (Each(Tick),)

    @override
    def view(self, ticks: tuple[Tick, ...]) -> int:
        return len(ticks)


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

        assert list(replay(Tally(), trace)) == []

    def it_refuses_records_of_two_monitors(self):
        both = Monitor("outer", Monitor("inner", Counter(by=1)))
        trace = records(both, (Tick(1),), "outer", "inner")

        with pytest.raises(AssertionError, match="'inner', 'outer'"):
            _ = list(replay(Counter(by=1), trace))
