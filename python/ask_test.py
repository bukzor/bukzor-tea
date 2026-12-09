from dataclasses import replace
from typing import TypeIs

import ask
from tea import hosting, tea, testing
from traces import ASKED_TWICE, ASKER_PERFORMER


class DescribeAsker:
    def it_totals_each_doubling_once_it_comes_back_behind_later_asks(self):
        performed: list[object] = []

        def record(caused: object, _give: hosting.Give) -> None:
            performed.append(caused)

        records = (
            hosting.Performer(ask.Hello, record)
            + hosting.Performer(ask.Double, record)
            + hosting.Performer(ask.Log, record)
        )

        world = testing.run(ask.Asker(), ASKED_TWICE, ASKER_PERFORMER + records)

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

        world = testing.run(two, ASKED_TWICE, ASKER_PERFORMER)

        assert world.shown[-1] == (
            tea.Placed(0, ask.View(24)),
            tea.Placed(1, ask.View(24)),
        )

    def it_nests(self):
        three = tea.MachinePair(ask.Asker(), tea.MachinePair(ask.Asker(), ask.Asker()))

        world = testing.run(three, ASKED_TWICE, ASKER_PERFORMER)

        assert world.shown[-1] == (
            tea.Placed(0, ask.View(24)),
            tea.Placed(1, (tea.Placed(0, ask.View(24)), tea.Placed(1, ask.View(24)))),
        )


ROW: testing.Script = (
    (0, (ask.Ask(5),)),
    (10, (tea.Placed(2, ask.Ask(7)),)),
    (20, (tea.Placed(0, ask.Ask(1)), tea.Placed(1, ask.Ask(2)))),
)
"""Asks: one to every part, one to the third, then to the first and second."""

PAIRS: testing.Script = (
    (0, (ask.Ask(5),)),
    (10, (tea.Placed(1, tea.Placed(1, ask.Ask(7))),)),
    (20, (tea.Placed(0, ask.Ask(1)), tea.Placed(1, tea.Placed(0, ask.Ask(2))))),
)
"""`ROW`, as it is given to a pair of pairs."""


def in_place(value: object) -> TypeIs[testing.InPlace[object, int]]:
    return isinstance(value, testing.InPlace)


def as_pairs(value: object) -> object:
    """`value` of a row of three, as it is of a pair of pairs: the row's place
    `0` is the pair's, and its place `i` beyond is `i - 1` within the pair's `1`.
    """
    match value:
        case tea.Placed(0, inner):
            return tea.Placed(0, inner)
        case tea.Placed(i, inner):
            return tea.Placed(1, tea.Placed(i - 1, inner))
        case _ if in_place(value) and value.place > 0:
            return testing.InPlace(
                1, testing.InPlace(value.place - 1, value.subscription)
            )
        case _ if in_place(value):
            return value
        case (tea.Placed() as first, tea.Placed() as second, tea.Placed() as third):
            rest = (tea.Placed(0, second.value), tea.Placed(1, third.value))
            return (first, tea.Placed(1, rest))
        case _:
            raise AssertionError(value)


def as_of_pairs(record: testing.Record) -> testing.Record:
    """`record` of a row of three, as it is of a pair of pairs."""
    match record:
        case testing.Updated(_, message, caused):
            caused = [as_pairs(c) for c in caused]
            return replace(record, message=as_pairs(message), caused=caused)
        case testing.Showed(_, view):
            return replace(record, view=as_pairs(view))
        case testing.Held(_, subscriptions):
            subscriptions = tuple(as_pairs(s) for s in subscriptions)
            return replace(record, subscriptions=subscriptions)
        case _:
            return record


def recorded[S, M, V, C](
    program: tea.Machine[S, M, V, C],
    script: testing.Script,
    performer: hosting.Performs[C],
) -> list[testing.Record]:
    """What a monitor of `program` records while a host with `performer` runs
    it through `script`.
    """
    records: list[testing.Record] = []
    with testing.monitoring("parts", into=records.append):
        _ = testing.run(tea.Monitor("parts", program), script, performer)
    return records


class DescribeARowOfThreeBesideAPairOfPairs:
    def it_records_the_same_once_its_places_are_renamed(self):
        asker = ask.Asker()
        row = tea.MachineParallel(asker, asker, asker)
        pairs = tea.MachinePair(asker, tea.MachinePair(asker, asker))

        of_the_row = recorded(row, ROW, ASKER_PERFORMER)
        of_the_pairs = recorded(pairs, PAIRS, ASKER_PERFORMER)

        assert [as_of_pairs(r) for r in of_the_row] == of_the_pairs
        assert len(of_the_pairs) == 49

    def it_has_no_event_for_the_second_of_a_pair_of_pairs_whole(self):
        """So the renaming is not onto: no event of the row becomes this one,
        which reaches both parts within the second.
        """
        asker = ask.Asker()
        pairs = tea.MachinePair(asker, tea.MachinePair(asker, asker))

        world = testing.run(
            pairs, ((0, (tea.Placed(1, ask.Ask(5)),)),), ASKER_PERFORMER
        )

        _, rest = world.shown[-1]
        assert [v.value for v in rest.value] == [ask.View(10), ask.View(10)]
