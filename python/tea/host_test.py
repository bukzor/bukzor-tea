from dataclasses import dataclass

from .fixtures import DOUBLER, Counter, Double, Doubled
from .host import Host, Performer, Read, SyncPerformer
from .pump import Hold, Show


@dataclass(frozen=True)
class DoubleTwice(Double):
    """That `n` be doubled, asked twice."""


def ignores(_caused: object, _give: object) -> None:
    pass


def reads_nothing(_read: Read) -> tuple[()]:
    return ()


class DescribeHost:
    def it_performs_a_cause_by_the_performer_of_a_class_it_is_of(self):
        arena = (
            Performer(Hold, ignores),
            Performer(Show, ignores),
            SyncPerformer(Read, reads_nothing),
        )
        host = Host(Counter(by=1), (DOUBLER, *arena))
        given: list[object] = []

        host.perform(DoubleTwice(3), given.append)

        assert given == [Doubled(3, 6)]
