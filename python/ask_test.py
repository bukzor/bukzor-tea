import ask
from tea import tea
from tea.testing import Give, Host, records
from tea.trace import as_json, from_json, replay
from traces import ASKED_TWICE, ASKER_KNOWN, asks

ASKS = (tea.Started(), ask.Ask(5), ask.Doubled(5, 10))


class DescribeAsker:
    def it_totals_each_doubling_once_it_comes_back_behind_later_asks(self):
        performed: list[ask.Caused] = []

        def perform(caused: ask.Caused, give: Give):
            performed.append(caused)
            asks(caused, give)

        host = Host(ask.ASKER, perform)
        for _, events in ASKED_TWICE:
            host.happen(*events)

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
        lines = [as_json(r) for r in records(ask.ASKER, ASKS, "asker")]
        trace = [from_json(line, ASKER_KNOWN) for line in lines]

        assert {r.function for r in trace} == {
            "init",
            "update",
            "view",
            "subscriptions",
        }
        assert list(replay(ask.ASKER, trace)) == []
