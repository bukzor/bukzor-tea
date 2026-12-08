"""A reading and what it was taken at, `Sample`; the subscription to the
latest event of a source taken at each event of another, `Sampled`; and its
mealy machine.
"""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import override

from .machine import Mealy, Source, Subscription, refuse_unless_class_of_events


@dataclass(frozen=True)
class Sample[Reading, At]:
    """`reading`, taken at `at`. `Sampled` gives the latest event of its source,
    taken at an event; a part may be handed a reading taken at anything.
    """

    reading: Reading
    at: At


@dataclass(frozen=True)
class Sampled[Reading = object, At = object](Subscription[Sample[Reading, At]]):
    """A subscription to the latest event of the class `source`, read at each
    event of the class `at`: `Sampled(Time, at=KeyDown)`, the time at each
    key-down.

    Its mealy machine keeps each reading, as the latest; at any other event of
    the class `at` it gives the latest reading, taken at that event; any other
    event changes nothing. At its first state it has seen no reading, and gives
    nothing.
    """

    source: type[Reading]
    at: type[At]

    def __post_init__(self) -> None:
        refuse_unless_class_of_events(self.source)
        refuse_unless_class_of_events(self.at)

    @property
    @override
    def sources(self) -> Sequence[Source]:
        return (self.source, self.at)

    @property
    @override
    def samples(self) -> Sequence[Source]:
        return (self.source,)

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
    ) -> tuple[Latest[Reading, At], Sequence[Sample[Reading, At]]]:
        if isinstance(event, self.sampled.source):
            return Latest(self.sampled, event), ()
        elif isinstance(event, self.sampled.at):
            return self, (Sample(self.reading, event),)
        else:
            return self, ()
