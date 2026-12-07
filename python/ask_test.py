import ask
from tea.testing import recorded, run
from traces import ASKED_TWICE, ASKER_PERFORMERS


class DescribeAsker:
    def it_totals_each_doubling_once_it_comes_back_behind_later_asks(self):
        performed: list[object] = []
        performers = (recorded(p, performed) for p in ASKER_PERFORMERS)

        world = run(ask.ASKER, ASKED_TWICE, *performers)

        assert performed == [
            ask.Hello(),
            ask.Double(5),
            ask.Log(5),
            ask.Double(7),
            ask.Log(7),
        ]
        # Each doubled is a later event, behind the second ask.
        assert world.shown == [ask.View(0), ask.View(10), ask.View(24)]
