import ask
from tea import tea
from tea.monitor import Record, replay
from tea.monitor_test import records
from tea.pump_test import Give, Host
from tea.wire import vocabulary


def asks(caused: ask.Caused, give: Give) -> None:
    """The asker's host modules: doubling, whose result is a `Doubled`, and
    notes, which do nothing.
    """
    match caused:
        case ask.Double(n):
            give(ask.Doubled(n, 2 * n))
        case ask.Hello() | ask.Log():
            pass


ASKS = (None, tea.Started(), ask.Ask(5), ask.Doubled(5, 10))

ASKER_KNOWN = vocabulary(ask, tea)
"""What a trace of the asker may hold: the dataclasses of these modules."""


class DescribeAsker:
    def it_totals_each_doubling_once_it_comes_back_behind_later_asks(self):
        performed: list[ask.Caused] = []

        def perform(caused: ask.Caused, give: Give):
            performed.append(caused)
            asks(caused, give)

        host = Host(ask.ASKER, perform)
        host.pump.append(ask.Ask(5))
        host.pump.append(ask.Ask(7))
        host.pump.drain()

        assert performed == [
            ask.Hello(),
            ask.Double(5),
            ask.Log(5),
            ask.Double(7),
            ask.Log(7),
        ]
        # Each doubled is a later event, behind the second ask.
        assert host.drawn == [ask.View(0), ask.View(10), ask.View(24)]

    def it_reproduces_its_trace_read_back_from_json_lines(self):
        lines = [r.as_json() for r in records(ask.ASKER, ASKS, "asker")]
        trace = [Record.from_json(line, ASKER_KNOWN) for line in lines]

        assert {r.function for r in trace} == {
            "init",
            "update",
            "view",
            "subscriptions",
        }
        assert list(replay(ask.ASKER, trace)) == []
