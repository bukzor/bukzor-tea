from collections.abc import Sequence

from .clock import Time
from .fixtures import Poke, Tick, TimeAtTick, time
from .machine import Each, Source
from .par import First, InPlace, Placed, Second
from .sampling import Sample, Sampled
from .testing import gives


def of_a_source(event: object, sources: Sequence[Source]) -> bool:
    """Whether `event` is an event of one of `sources`: of its class, in no
    place or in places at any depth.
    """
    while isinstance(event, Placed):
        event = event.value
    return isinstance(event, tuple(sources))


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

    def it_gives_the_same_at_its_sources_events_alone(self):
        in_first = InPlace[TimeAtTick, First[TimeAtTick]](First, Sampled(Time, at=Tick))
        placed = InPlace[First[TimeAtTick], Second[First[TimeAtTick]]](Second, in_first)
        events = (
            *(time(1), Second(First(Tick(1))), Second(time(2))),
            *(Second(First(time(3))), Poke(), Second(First(Poke()))),
            *(Second(First(Tick(2))), First(Tick(3)), Tick(4)),
        )
        at_sources = [e for e in events if of_a_source(e, placed.sources)]

        assert gives(placed, events) == [
            Second(First(Sample(time(1), Tick(1)))),
            Second(First(Sample(time(3), Tick(2)))),
            Second(First(Sample(time(3), Tick(4)))),
        ]
        assert gives(placed, at_sources) == gives(placed, events)
