from ..core.fixtures import Counter
from .monitor import Monitor, Record, monitoring


class DescribeMonitor:
    def it_records_only_the_monitors_named(self):
        records: list[Record] = []
        with monitoring("b", into=records.append):
            _ = Monitor("a", Counter(by=1)).init()
            _ = Monitor("b", Counter(by=1)).init()

        assert [r.monitor for r in records] == ["b"]
