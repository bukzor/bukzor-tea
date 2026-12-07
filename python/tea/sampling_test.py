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
    def it_matches_a_sample_of_its_source_taken_at_its_class_only(self):
        at_tick = Sample(time(1), Tick(7))

        assert Sampled(Time, at=Tick).match(at_tick) == at_tick
        assert Sampled(Time, at=Poke).match(at_tick) is None
        assert Sampled(Poke, at=Tick).match(at_tick) is None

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

    def it_matches_each_sample_its_machine_gives(self):
        sampled = Sampled(Time, at=Tick)
        samples = gives(sampled, TICKS_AND_READINGS)

        assert samples
        assert [sampled.match(s) for s in samples] == samples
