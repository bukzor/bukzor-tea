"""Three suspected faults, tested; each test asserts what was observed."""

import ask
from tea import tea
from tea.clock import Time
from tea.fixtures import Tick, time
from tea.host import Give, Performer
from tea.machine import Each
from tea.par import First, InPlace, Second
from tea.par_test import of_a_source
from tea.sampling import Sample, Sampled
from tea.testing import gives, run
from traces import ASKER_PERFORMER, notes


class DescribeThinningWithPlaces:
    def it_loses_the_sample_when_a_placed_reading_is_thinned_for(self):
        sampled = Sampled(Time, at=Tick)
        stream = (time(3), First(time(9)), Tick(1))
        thinned = (First(time(9)), Tick(1))

        assert gives(sampled, stream) == [Sample(time(3), Tick(1))]
        assert gives(sampled, thinned) == []

    def it_loses_the_sample_in_a_place_too(self):
        in_second = InPlace(Second, Sampled(Time, at=Tick))
        stream = (Second(time(3)), First(time(9)), Tick(1))
        thinned = (First(time(9)), Tick(1))

        assert gives(in_second, stream) == [Second(Sample(time(3), Tick(1)))]
        assert gives(in_second, thinned) == []


class DescribeSourceThatIsAPlaceClass:
    def it_gives_at_an_event_that_is_of_no_source(self):
        event = First(Tick(1))

        assert gives(Each(First), [event]) == [event]
        assert not of_a_source(event, Each(First).sources)


class DescribeModuleKeepingItsFirstGive:
    def it_gives_each_result_in_the_first_causes_place(self):
        kept: list[Give] = []

        def double_through_first(caused: ask.Double, give: Give) -> None:
            if not kept:
                kept.append(give)
            kept[0](ask.Doubled(caused.n, 2 * caused.n))

        performer = (
            Performer(ask.Double, double_through_first)
            + Performer(ask.Hello, notes)
            + Performer(ask.Log, notes)
        )
        script = ((0, (First(ask.Ask(5)), Second(ask.Ask(7)))),)

        world = run(tea.Par(ask.Asker(), ask.Asker()), script, performer)
        library = run(
            tea.Par(ask.Asker(), ask.Asker()), script, ASKER_PERFORMER
        )

        assert library.shown[-1] == (ask.View(10), ask.View(14))
        assert world.shown[-1] == (ask.View(24), ask.View(0))
