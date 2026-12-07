from collections.abc import Iterable, Sequence

from .changes import Changes, Hold, Show
from .clock import Time
from .fixtures import Poke, Tick
from .loop import Output
from .machine import Each, Subscription
from .sampling import Sampled


def changes_at(
    outputs: Iterable[tuple[Sequence[Subscription[object]], bool]],
) -> list[Hold | Show[bool]]:
    """What `Changes` gives at each output, each its subscriptions and view."""
    changes, given = Changes[bool](), list[Hold | Show[bool]]()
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
