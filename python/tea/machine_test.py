from .fixtures import Poke, Tick
from .machine import Each
from .testing import gives


class DescribeEach:
    def it_gives_at_each_event_just_what_it_matches(self):
        each, events = Each(Tick), (Tick(1), Poke(), Tick(2))

        assert gives(each, events) == [Tick(1), Tick(2)]
        assert gives(each, events) == [
            m for e in events if (m := each.match(e)) is not None
        ]
