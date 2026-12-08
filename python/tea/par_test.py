import random
from collections.abc import Iterable, Sequence

import pytest

from .clock import Time
from .fixtures import (
    Counter,
    Doubled,
    FirstDoubled,
    Poke,
    Tick,
    TimeAtTick,
    TimesPokesOnceTicked,
    Tock,
    Twice,
    Witness,
    time,
)
from .host import Started
from .loop import Output
from .machine import Each, Machine, Placed, Source, Subscription
from .par import First, InPlace, MachinePair, Second
from .run import begin
from .sampling import Sample, Sampled
from .testing import gives

type Part = Machine[object, object, object, object]
type InAPlace = First[object] | Second[object]
type PairOutput = Output[InAPlace, tuple[First[object], Second[object]], InAPlace]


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


def listed[Message, View, Caused](
    output: Output[Message, View, Caused],
) -> Output[Message, View, Caused]:
    """`output`, its sequences as lists: so outputs equal as sequences are `==`."""
    return Output(list(output.caused), list(output.subscriptions), output.view)


def par_run(
    first: Part, second: Part, events: Iterable[object]
) -> list[list[PairOutput]]:
    """The first state's output, then each event's outputs, of the run of
    `MachinePair(first, second)`.
    """
    run, output = begin(MachinePair(first, second))
    outputs = [[listed(output)]]
    for event in events:
        run, more = run.step(event)
        outputs.append([listed(o) for o in more])
    return outputs


def share(event: object, place: type[Placed[object]]) -> Sequence[object]:
    """What the part in `place` is given of `event`: one in no place, as itself;
    one in `place`, the value placed; one in another place, nothing.
    """
    if not isinstance(event, Placed):
        return (event,)
    elif isinstance(event, place):
        return (event.value,)
    else:
        return ()


def beside(
    first: Output[object, object, object],
    second: Output[object, object, object],
    caused: Sequence[InAPlace],
) -> PairOutput:
    """The output of a pair whose parts' latest outputs are `first` and
    `second`, of a call that caused `caused`.
    """
    subscriptions: list[Subscription[InAPlace]] = [
        *(InPlace[object, First[object]](First, s) for s in first.subscriptions),
        *(InPlace[object, Second[object]](Second, s) for s in second.subscriptions),
    ]
    view = (First(first.view), Second(second.view))
    return Output(list(caused), subscriptions, view)


def side_by_side(
    first: Part, second: Part, events: Iterable[object]
) -> list[list[PairOutput]]:
    """The first state's output, then each event's outputs, of the runs of
    `first` and `second` side by side: each stepped at its share of each event;
    at each, the first's outputs, then the second's, each beside the other's
    latest, and what it caused in its place.
    """
    run_1, latest_1 = begin(first)
    run_2, latest_2 = begin(second)
    outputs = [[beside(latest_1, latest_2, ())]]
    for event in events:
        at_event: list[PairOutput] = []
        for given in share(event, First):
            run_1, more = run_1.step(given)
            for latest_1 in more:
                caused = [First(c) for c in latest_1.caused]
                at_event.append(beside(latest_1, latest_2, caused))
        for given in share(event, Second):
            run_2, more = run_2.step(given)
            for latest_2 in more:
                caused = [Second(c) for c in latest_2.caused]
                at_event.append(beside(latest_1, latest_2, caused))
        outputs.append(at_event)
    return outputs


UNPLACED = (time(1), time(2), Tick(1), Tock(2), Poke(), Started(), Doubled(1, 2))


def an_event(rng: random.Random, depth: int = 0) -> object:
    """An event of `UNPLACED`, in no place or in up to two."""
    if depth < 2 and rng.random() < 0.5:
        return rng.choice((First, Second))(an_event(rng, depth + 1))
    else:
        return rng.choice(UNPLACED)


class DescribeRunOfPar:
    @pytest.mark.parametrize(
        ("first", "second"),
        [
            pytest.param(Counter(by=1), Witness(), id="counter, witness"),
            pytest.param(Twice(), Twice(), id="twice, twice"),
            pytest.param(
                FirstDoubled(ns=(1, 2)), TimesPokesOnceTicked(), id="doubler, poked"
            ),
            pytest.param(
                TimesPokesOnceTicked(), FirstDoubled(ns=(1,)), id="poked, doubler"
            ),
            pytest.param(
                MachinePair(Witness(), FirstDoubled(ns=(1,))),
                TimesPokesOnceTicked(),
                id="(witness, doubler), poked",
            ),
            pytest.param(
                Twice(),
                MachinePair(TimesPokesOnceTicked(), Counter(by=2)),
                id="twice, (poked, counter)",
            ),
        ],
    )
    def it_is_its_parts_runs_side_by_side(self, first: Part, second: Part):
        rng = random.Random(46)
        for _ in range(300):
            events = [an_event(rng) for _ in range(rng.randrange(9))]

            assert par_run(first, second, events) == side_by_side(
                first, second, events
            ), events
