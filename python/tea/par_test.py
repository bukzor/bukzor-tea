from .fixtures import Tick
from .machine import Each
from .par import First, InPlace, Second
from .testing import gives


class DescribeInPlace:
    def it_gives_what_its_subscription_gives_at_events_in_no_place_or_its_own(self):
        in_first = InPlace[Tick, First[Tick]](First, Each(Tick))
        events = (Tick(1), First(Tick(2)), Second(Tick(3)))

        assert gives(in_first, events) == [First(Tick(1)), First(Tick(2))]

    def it_nests(self):
        in_first = InPlace[Tick, First[Tick]](First, Each(Tick))
        in_second_first = InPlace[First[Tick], Second[First[Tick]]](Second, in_first)
        events = (Tick(1), First(Tick(2)), Second(First(Tick(3))), Second(Tick(4)))

        assert gives(in_second_first, events) == [
            Second(First(Tick(1))),
            Second(First(Tick(3))),
            Second(First(Tick(4))),  # in no place, within the second
        ]
