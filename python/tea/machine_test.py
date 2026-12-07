from .fixtures import Poke, Tick
from .machine import Each
from .par import First
from .testing import gives


class DescribeEach:
    def it_gives_at_each_event_just_what_it_matches(self):
        each, events = Each(Tick), (Tick(1), Poke(), Tick(2))

        assert gives(each, events) == [Tick(1), Tick(2)]


class DescribeSource:
    def it_is_never_a_place_class_as_each_of_one_gives_at_an_event_of_none(self):
        # Places are looked through, so no event is of `First`.
        assert gives(Each[First[Tick]](First), [First(Tick(1))]) == [First(Tick(1))]
