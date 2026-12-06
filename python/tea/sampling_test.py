from .host import Instant, Time
from .machine_test import Poke, Tick, given
from .sampling import Sample, Sampled

type TimeAtTick = Sample[Time, Tick]


def time(ms: int) -> Time:
    return Time(Instant(ms))


TICKS_AND_READINGS = (Tick(6), time(100), time(150), Tick(7), Poke(), Tick(8))


class DescribeSampled:
    def it_matches_a_sample_of_its_source_taken_at_its_class_only(self):
        at_tick = Sample(time(1), Tick(7))

        assert Sampled(Time, at=Tick).match(at_tick) == at_tick
        assert Sampled(Time, at=Poke).match(at_tick) is None
        assert Sampled(Poke, at=Tick).match(at_tick) is None

    def it_gives_the_latest_reading_at_each_event_it_is_taken_at(self):
        assert given(Sampled(Time, at=Tick), TICKS_AND_READINGS) == [
            Sample(time(150), Tick(7)),
            Sample(time(150), Tick(8)),
        ]

    def it_matches_each_sample_its_machine_gives(self):
        sampled = Sampled(Time, at=Tick)
        samples = given(sampled, TICKS_AND_READINGS)

        assert samples
        assert [sampled.match(s) for s in samples] == samples
