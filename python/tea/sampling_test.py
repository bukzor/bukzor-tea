from collections.abc import Callable, Iterator, Sequence
from itertools import chain, combinations, product

import pytest

from .clock import Time
from .fixtures import Poke, Position, Tick, Tock, time
from .machine import Subscription
from .par import First, InPlace, Second
from .sampling import Sample, Sampled
from .testing import gives

TICKS_AND_READINGS = (Tick(6), time(100), time(150), Tick(7), Poke(), Tick(8))

EVENTS: Sequence[Callable[[int], object]] = (Tick, Tock, lambda _: Poke())
"""What a stream's events are made of, each from its place: a tock is a tick."""

DENSE: Sequence[type[object]] = (Time, Position)

TAKEN_AT: Sequence[type[object]] = (Tick, Tock, Poke, Time, Position, object)


def host_streams(length: int) -> Iterator[tuple[object, ...]]:
    """Each stream of `length` events, as a host with two dense sources gives
    it: just before each event, a reading of the time, then of the position.
    """
    for makers in product(EVENTS, repeat=length):
        yield tuple(
            chain.from_iterable(
                (time(10 * n), Position(n), make(n)) for n, make in enumerate(makers)
            )
        )


def thinnings(
    stream: Sequence[object], source: type[object], at: type[object]
) -> Iterator[set[int]]:
    """Each set of the places of readings of `source` in `stream` that a
    thinning for `at` keeps: the latest before each event of `at`, and any
    others.
    """
    readings = [i for i, e in enumerate(stream) if isinstance(e, source)]
    required: set[int] = set()
    for j, event in enumerate(stream):
        before = [i for i in readings if i < j]
        if isinstance(event, at) and not isinstance(event, source) and before:
            required.add(before[-1])
    optional = [i for i in readings if i not in required]
    for count in range(len(optional) + 1):
        for extra in combinations(optional, count):
            yield required.union(extra)


def starts(
    stream: Sequence[object], source: type[object], kept: set[int]
) -> Iterator[int]:
    """Each place in `stream` that a machine may start at, the same in its
    thinning: the head, just after an event not a reading of `source`, and just
    after a reading kept.
    """
    yield 0
    for i, event in enumerate(stream):
        if i in kept or not isinstance(event, source):
            yield i + 1


class DescribeSampled:
    def it_gives_the_latest_reading_at_each_event_it_is_taken_at(self):
        assert gives(Sampled(Time, at=Tick), TICKS_AND_READINGS) == [
            Sample(time(150), Tick(7)),
            Sample(time(150), Tick(8)),
        ]

    def it_refuses_a_place_class_taken_at(self):
        with pytest.raises(AssertionError, match="First"):
            _ = Sampled[Time, First[Tick]](Time, at=First)

    def it_gives_the_same_at_a_stream_as_at_each_thinning_of_it(self):
        for stream in chain.from_iterable(host_streams(n) for n in range(1, 5)):
            for source, at in product(DENSE, TAKEN_AT):
                sampled = Sampled(source, at=at)
                for kept in thinnings(stream, source, at):
                    in_thinned = [
                        i in kept or not isinstance(e, source)
                        for i, e in enumerate(stream)
                    ]
                    thinned = [e for e, i in zip(stream, in_thinned, strict=True) if i]
                    for start in starts(stream, source, kept):
                        assert gives(sampled, stream[start:]) == gives(
                            sampled, thinned[sum(in_thinned[:start]) :]
                        ), (source, at, stream, kept, start)

    @pytest.mark.parametrize(
        ("subscription", "stream", "given"),
        [
            pytest.param(
                Sampled(Time, at=Tick),
                (time(3), First(time(9)), Tick(1)),
                [Sample(time(3), Tick(1))],
                id="alone",
            ),
            pytest.param(
                InPlace[Sample[Time, Tick], Second[Sample[Time, Tick]]](
                    Second, Sampled(Time, at=Tick)
                ),
                (Second(time(3)), First(time(9)), Tick(1)),
                [Second(Sample(time(3), Tick(1)))],
                id="in a place",
            ),
        ],
    )
    def it_gives_otherwise_if_a_reading_in_a_place_counts_for_the_thinning(
        self,
        subscription: Subscription[object],
        stream: Sequence[object],
        given: list[object],
    ):
        # Counted, the placed reading is the latest before the tick, and the one
        # before it may be dropped.
        assert gives(subscription, stream) == given
        assert gives(subscription, stream[1:]) == []
