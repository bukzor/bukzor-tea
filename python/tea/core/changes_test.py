from collections.abc import Iterable, Sequence

import pytest

from .changes import Changes, Hold, Show
from .clock import Time
from .fixtures import Poke, Tick
from .loop import Output
from .machine import Each, Subscription, key
from .sampling import Sampled

NAN = float("nan")


def changes_at(
    outputs: Iterable[tuple[Sequence[Subscription[object]], object]],
) -> list[Hold | Show[object]]:
    """What `Changes` gives at each output, each its subscriptions and view."""
    changes, given = Changes[object](), list[Hold | Show[object]]()
    for subscriptions, view in outputs:
        changes, more = changes.step(Output((), subscriptions, view))
        given += more
    return given


class DescribeChanges:
    def it_gives_hold_and_show_only_when_what_they_name_changes(self):
        on, off = (Each(Poke), Each(Tick)), (Each(Poke),)

        given = changes_at(((off, False), (on, True), (on, True), (off, False)))

        assert given == [
            *(Hold((Poke,)), Show(False)),
            *(Hold((Poke, Tick)), Show(True)),
            *(Hold((Poke,)), Show(False)),
        ]

    def it_gives_no_hold_when_the_subscriptions_change_but_not_their_sources(self):
        holds = (Sampled(Time, at=Tick), Each(Poke))
        more = (*holds, Sampled(Time, at=Poke))

        given = changes_at(((holds, False), (more, False), (holds, False)))

        assert given == [Hold((Time, Tick, Poke)), Show(False)]

    @pytest.mark.parametrize(
        ("views", "shown"),
        [
            pytest.param((True, 1), (True, 1), id="True and then 1"),
            pytest.param((1, 1.0), (1, 1.0), id="1 and then 1.0"),
            pytest.param((NAN, float("nan")), (NAN,), id="two nans"),
            pytest.param(((1, 2), [1, 2]), ((1, 2),), id="a tuple and then a list"),
        ],
    )
    def it_shows_a_view_unless_it_is_equal_to_the_one_shown(
        self, views: Sequence[object], shown: Sequence[object]
    ):
        given = changes_at(((), view) for view in views)

        assert key(given) == key([Hold(()), *map(Show, shown)]), given
