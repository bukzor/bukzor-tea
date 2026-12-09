from collections.abc import Iterable

from ..core.core import Machine, Output, Started, begin
from ..core.fixtures import Counter, Doubled, FirstDoubled
from .monitor import Monitor, Record, monitoring

STARTED_THEN_DOUBLED = (Started(), Doubled(1, 2))


def outputs[State, Message, View, Caused](
    program: Machine[State, Message, View, Caused], events: Iterable[object]
) -> list[Output[Message, View, Caused]]:
    """The output of `program`'s first state, then of each call its run makes
    at `events`.
    """
    run, first = begin(program)
    given = [first]
    for event in events:
        run, more = run.step(event)
        given += more
    return given


class DescribeMonitor:
    def it_records_only_the_monitors_named(self):
        records: list[Record] = []
        with monitoring("b", into=records.append):
            _ = Monitor("a", Counter(by=1)).init()
            _ = Monitor("b", Counter(by=1)).init()

        assert [r.monitor for r in records] == ["b"]

    def it_gives_what_its_machine_gives_monitored_or_not(self):
        program = FirstDoubled(ns=(1, 2))
        given = outputs(program, STARTED_THEN_DOUBLED)

        assert outputs(Monitor("m", program), STARTED_THEN_DOUBLED) == given
        records: list[Record] = []
        with monitoring("m", into=records.append):
            assert outputs(Monitor("m", program), STARTED_THEN_DOUBLED) == given
        assert records
