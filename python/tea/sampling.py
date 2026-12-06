"""A reading of a dense source taken at an event of another, `Sample`; the
subscription to such readings, `Sampled`; and its mealy machine.
"""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import override

from .machine import Each, Mealy, Source, Subscription


@dataclass(frozen=True)
class Sample[Reading, At]:
    """A reading of a dense source, taken at an event."""

    reading: Reading
    at: At


@dataclass(frozen=True)
class Sampled[Reading = object, At = object](Subscription[Sample[Reading, At]]):
    """A reading of the dense source `source`, taken at each event of the class
    `at`: `Sampled(Time, at=KeyDown)`, the time at each key-down.

    Its mealy machine is stepped at each reading and each event of `at`, and
    at each event of `at` gives the latest reading, taken at it. At its first
    state it has seen no reading, and gives nothing.
    """

    source: type[Reading]
    at: type[At]

    @property
    @override
    def sources(self) -> Sequence[Source]:
        return (self.source, self.at)

    @override
    def match(self, event: object) -> Sample[Reading, At] | None:
        match event:
            # `object() as`: each field typed `object`, not unknown, so that
            # `isinstance` narrows it
            case Sample(object() as reading, object() as at) if isinstance(
                reading, self.source
            ) and isinstance(at, self.at):
                return Sample(reading, at)
            case _:
                return None

    @override
    def step(
        self, event: object
    ) -> tuple[Mealy[Sample[Reading, At]], Sequence[Sample[Reading, At]]]:
        if isinstance(event, self.source):
            return Latest(self, event), ()
        else:
            return self, ()


@dataclass(frozen=True)
class Latest[Reading, At](Mealy[Sample[Reading, At]]):
    """The mealy machine of `sampled` once it has seen a reading: `reading`, the
    latest.
    """

    sampled: Sampled[Reading, At]
    reading: Reading

    @override
    def step(
        self, event: object
    ) -> tuple["Latest[Reading, At]", Sequence[Sample[Reading, At]]]:
        if isinstance(event, self.sampled.source):
            return Latest(self.sampled, event), ()
        elif isinstance(event, self.sampled.at):
            return self, (Sample(self.reading, event),)
        else:
            return self, ()


@dataclass(frozen=True)
class Waiting:
    """An event, `at`, waiting for a reading of the dense source `source`."""

    source: type[object]
    at: object


def arrivals(
    subscriptions: Sequence[Subscription[object]], event: object
) -> Sequence[object]:
    """`event`, if one of `subscriptions` matches it, and an event waiting for a
    reading for each `Sampled` among them taken at it; each once, however many
    of them ask for it, in the order of the first that does.
    """
    arrived: list[object] = []
    for s in subscriptions:
        match s:
            case _ if s.match(event) is not None:
                arrival = event
            case Sampled(source, at) if isinstance(event, at):
                arrival = Waiting(source, event)
            case _:
                continue
        if arrival not in arrived:
            arrived.append(arrival)
    return arrived


def served(subscriptions: Sequence[Subscription[object]]) -> tuple[Each[object], ...]:
    """What a host runs for `subscriptions`: each `Sampled` as its source and the
    class it is taken at, and each `Each` as itself; each once.
    """
    each: list[Each[object]] = []
    for s in subscriptions:
        match s:
            case Sampled(source, at):
                each += (Each(source), Each(at))
            case Each():
                each.append(s)
            case _:
                raise AssertionError(s)
    return tuple(dict.fromkeys(each))
