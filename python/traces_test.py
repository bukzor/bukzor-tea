import pytest

from tea.monitor import Record
from traces import SPEC, TRACES, Trace

each_trace = pytest.mark.parametrize(
    "trace", TRACES, ids=[str(t.path.relative_to(SPEC)) for t in TRACES]
)


class DescribeTraces:
    @each_trace
    def it_is_on_disk_as_the_python_writes_it(self, trace: Trace):
        assert trace.path.read_text(encoding="utf-8") == trace.text()

    @each_trace
    def it_replays_read_back_from_disk(self, trace: Trace):
        lines = trace.path.read_text(encoding="utf-8").splitlines()
        read = [Record.from_json(line, trace.known) for line in lines]

        assert read
        assert list(trace.divergences(read)) == []
