from collections.abc import Callable, Iterator, Sequence
from itertools import chain, combinations, product

from .clock import Time
from .fixtures import Poke, Tick, Tock, time
from .sampling import Sample, Sampled
from .testing import gives

TICKS_AND_READINGS = (Tick(6), time(100), time(150), Tick(7), Poke(), Tick(8))

EVENTS: Sequence[Callable[[int], object]] = (Tick, Tock, lambda _: Poke())
"""What a stream's events are made of, each from its place: a tock is a tick."""

TAKEN_AT: Sequence[type[object]] = (Tick, Tock, Poke, object)


def dense_streams(length: int) -> Iterator[tuple[object, ...]]:
    """Each stream of `length` events, with a reading of the time just before
    each: dense in the time.
    """
    for makers in product(EVENTS, repeat=length):
        yield tuple(
            chain.from_iterable(
                (time(10 * n), make(n)) for n, make in enumerate(makers)
            )
        )


def thinnings(dense: Sequence[object], at: type[object]) -> Iterator[set[int]]:
    """Each set of the places of readings in `dense` that a thinning for `at`
    keeps: every reading just before an event of `at`, and any others.
    """
    readings = [i for i, e in enumerate(dense) if isinstance(e, Time)]
    required = {i for i in readings if isinstance(dense[i + 1], at)}
    optional = [i for i in readings if i not in required]
    for count in range(len(optional) + 1):
        for extra in combinations(optional, count):
            yield required.union(extra)


def starts(dense: Sequence[object], kept: set[int]) -> Iterator[int]:
    """Each place in `dense` that a machine may start at, the same in its
    thinning: the head, just after an event not a reading, and just after a
    reading kept.
    """
    yield 0
    for i, event in enumerate(dense):
        if i in kept or not isinstance(event, Time):
            yield i + 1


class DescribeSampled:
    def it_gives_the_latest_reading_at_each_event_it_is_taken_at(self):
        assert gives(Sampled(Time, at=Tick), TICKS_AND_READINGS) == [
            Sample(time(150), Tick(7)),
            Sample(time(150), Tick(8)),
        ]

    def it_gives_the_same_at_a_dense_stream_as_at_each_thinning_of_it(self):
        for dense in chain.from_iterable(dense_streams(n) for n in range(1, 5)):
            for at in TAKEN_AT:
                sampled = Sampled(Time, at=at)
                for kept in thinnings(dense, at):
                    in_thinned = [
                        i in kept or not isinstance(e, Time)
                        for i, e in enumerate(dense)
                    ]
                    thinned = [e for e, i in zip(dense, in_thinned, strict=True) if i]
                    for start in starts(dense, kept):
                        assert gives(sampled, dense[start:]) == gives(
                            sampled, thinned[sum(in_thinned[:start]) :]
                        ), (at, dense, kept, start)
