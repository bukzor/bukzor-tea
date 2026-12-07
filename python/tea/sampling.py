"""The latest event of a source and the event it was taken at, `Sample`; the
subscription to such samples, `Sampled`; and its mealy machine.
"""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import override

from .machine import Mealy, Source, Subscription


@dataclass(frozen=True)
class Sample[Reading, At]:
    """The latest event of a source, its reading; and the event it was taken at."""

    reading: Reading
    at: At


@dataclass(frozen=True)
class Sampled[Reading = object, At = object](Subscription[Sample[Reading, At]]):
    """A subscription to the latest event of `source`, read at each event of the
    class `at`: `Sampled(Time, at=KeyDown)`, the time at each key-down.

    Its mealy machine is stepped at each reading and each event of `at`. A
    reading it keeps, as the latest; at any other event of `at` it gives the
    latest reading, taken at that event. At its first state it has seen no
    reading, and gives nothing.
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
    ) -> tuple[Latest[Reading, At], Sequence[Sample[Reading, At]]]:
        if isinstance(event, self.sampled.source):
            return Latest(self.sampled, event), ()
        elif isinstance(event, self.sampled.at):
            return self, (Sample(self.reading, event),)
        else:
            return self, ()
