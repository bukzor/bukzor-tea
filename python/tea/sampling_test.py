from .clock import Time
from .fixtures import Poke, Tick, time
from .sampling import Sample, Sampled
from .testing import gives

TICKS_AND_READINGS = (Tick(6), time(100), time(150), Tick(7), Poke(), Tick(8))

DENSE = (time(100), Tick(6), time(110), Poke(), time(120), Poke(), time(130), Tick(7))
"""A reading of the time just before every other event."""

THINNED = (time(100), Tick(6), Poke(), Poke(), time(130), Tick(7))
"""`DENSE`, keeping of its readings only those just before a tick."""


class DescribeSampled:
    def it_gives_the_latest_reading_at_each_event_it_is_taken_at(self):
        assert gives(Sampled(Time, at=Tick), TICKS_AND_READINGS) == [
            Sample(time(150), Tick(7)),
            Sample(time(150), Tick(8)),
        ]

    def it_gives_the_same_with_only_the_readings_just_before_its_events(self):
        sampled = Sampled(Time, at=Tick)

        assert gives(sampled, DENSE) == gives(sampled, THINNED)
        # its machine started after the first tick, as when taken up there
        assert gives(sampled, DENSE[2:]) == gives(sampled, THINNED[2:])
