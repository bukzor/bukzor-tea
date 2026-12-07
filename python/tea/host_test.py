from dataclasses import dataclass

from .fixtures import DOUBLER, Counter, Double, Doubled, Tick
from .host import Give, Host, Performer, Read, SyncPerformer
from .pump import Hold, Show
from .testing import World


@dataclass(frozen=True)
class DoubleTwice(Double):
    """That `n` be doubled, asked twice."""


def ignores(_caused: object, _give: object) -> None:
    pass


def reads_nothing(_read: Read) -> tuple[()]:
    return ()


def ticks_once_started(_hold: Hold, give: Give) -> None:
    """A source that gives a tick as it is started."""
    give(Tick(1))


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

    def it_takes_what_a_source_gives_as_it_is_started(self):
        world = World[int]()

        _ = Host(
            Counter(by=1), (*world.performers, Performer(Hold, ticks_once_started))
        )

        assert world.shown == [0, 1]

    def it_takes_what_a_source_gives_after_the_drain_that_started_it(self):
        world = World[int]()
        started: list[Give] = []
        _ = Host(
            Counter(by=1),
            (*world.performers, Performer(Hold, lambda _, give: started.append(give))),
        )
        (give,) = started

        give(Tick(1))

        assert world.shown == [0, 1]
