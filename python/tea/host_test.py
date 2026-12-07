from dataclasses import dataclass

from .fixtures import Counter
from .host import Host, Performer
from .pump import Hold, Show
from .testing import DOUBLER, Double, Doubled


@dataclass(frozen=True)
class DoubleTwice(Double):
    """That `n` be doubled, asked twice."""


def ignores(_caused: object, _give: object) -> None:
    pass


class DescribeHost:
    def it_performs_a_cause_by_the_performer_of_a_class_it_is_of(self):
        arena = (Performer(Hold, ignores), Performer(Show, ignores))
        host = Host(Counter(by=1), (DOUBLER, *arena))
        given: list[object] = []

        host.perform(DoubleTwice(3), given.append)

        assert given == [Doubled(3, 6)]
