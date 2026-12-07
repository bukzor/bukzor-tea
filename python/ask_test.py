import ask
from tea.testing import Give, run
from traces import ASKED_TWICE, asks


class DescribeAsker:
    def it_totals_each_doubling_once_it_comes_back_behind_later_asks(self):
        performed: list[ask.Caused] = []

        def perform(caused: ask.Caused, give: Give):
            performed.append(caused)
            asks(caused, give)

        host = run(ask.ASKER, ASKED_TWICE, perform)

        assert performed == [
            ask.Hello(),
            ask.Double(5),
            ask.Log(5),
            ask.Double(7),
            ask.Log(7),
        ]
        # Each doubled is a later event, behind the second ask.
        assert host.drawn == [ask.View(0), ask.View(10), ask.View(24)]
