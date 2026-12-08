import ask
from tea import tea
from tea.host import Performer
from tea.machine import Give
from tea.testing import run
from traces import ASKED_TWICE, ASKER_PERFORMER


class DescribeAsker:
    def it_totals_each_doubling_once_it_comes_back_behind_later_asks(self):
        performed: list[object] = []

        def record(caused: object, _give: Give) -> None:
            performed.append(caused)

        records = (
            Performer(ask.Hello, record)
            + Performer(ask.Double, record)
            + Performer(ask.Log, record)
        )

        world = run(ask.Asker(), ASKED_TWICE, ASKER_PERFORMER + records)

        assert performed == [
            ask.Hello(),
            ask.Double(5),
            ask.Log(5),
            ask.Double(7),
            ask.Log(7),
        ]
        # Each doubled is a later event, behind the second ask.
        assert world.shown == [ask.View(0), ask.View(10), ask.View(24)]


class DescribeAskersSideBySide:
    def it_gives_each_only_the_doublings_it_caused(self):
        two = tea.MachinePair(ask.Asker(), ask.Asker())

        world = run(two, ASKED_TWICE, ASKER_PERFORMER)

        assert world.shown[-1] == (tea.First(ask.View(24)), tea.Second(ask.View(24)))

    def it_nests(self):
        three = tea.MachinePair(ask.Asker(), tea.MachinePair(ask.Asker(), ask.Asker()))

        world = run(three, ASKED_TWICE, ASKER_PERFORMER)

        assert world.shown[-1] == (
            tea.First(ask.View(24)),
            tea.Second((tea.First(ask.View(24)), tea.Second(ask.View(24)))),
        )
