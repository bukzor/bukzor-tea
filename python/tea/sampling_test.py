from dataclasses import dataclass

from tea import tea


@dataclass(frozen=True)
class Tick:
    """A numbered tick."""

    n: int


@dataclass(frozen=True)
class Poke:
    """A poke, which carries nothing."""


type TimeAtTick = tea.Sample[tea.Time, Tick]


def time(ms: int) -> tea.Time:
    return tea.Time(tea.Instant(ms))


class DescribeSampled:
    def it_matches_a_sample_of_its_source_taken_at_its_class_only(self):
        at_tick = tea.Sample(time(1), Tick(7))

        assert tea.Sampled(tea.Time, at=Tick).match(at_tick) == at_tick
        assert tea.Sampled(tea.Time, at=Poke).match(at_tick) is None
        assert tea.Sampled(Poke, at=Tick).match(at_tick) is None

    def it_gives_the_latest_reading_at_each_event_it_is_taken_at(self):
        machine: tea.Mealy[TimeAtTick] = tea.Sampled(tea.Time, at=Tick)
        given: list[TimeAtTick] = []
        for event in (Tick(6), time(100), time(150), Tick(7), Poke(), Tick(8)):
            machine, more = machine.step(event)
            given += more

        assert given == [
            tea.Sample(time(150), Tick(7)),
            tea.Sample(time(150), Tick(8)),
        ]
