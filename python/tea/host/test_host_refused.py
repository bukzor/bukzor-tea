"""What the checker refuses: a host none of whose program's modules performs a
class of cause its program causes, in any place, or none of whose world's
modules performs `Show`; and so a program that causes `Hold` with no module of
its own of it, and a row of two or three whose part causes what no module
performs; so too where the performer is made inline, of a module that takes
whatever it is handed. And an event of a dataclass not frozen, which is
not hashable, given by the world or returned by a sync module; and what is no
event, as a class given for its instance, or `None`. Excluded from the checks:
`host_test.py` has pyright check a copy of it, and expects each call below
refused, and nothing else.
"""

from dataclasses import dataclass

from tea.core.changes import Hold
from tea.core.fixtures import (
    Counter,
    Double,
    Doubled,
    FirstDoubled,
    Poke,
    Witness,
)
from tea.core.machine import Give
from tea.core.par import MachinePair, MachineParallel
from tea.core.run import Running
from tea.host.fixtures import DOUBLER
from tea.host.hosting import NOBODY, Host, Performer, Read, SyncPerformer
from tea.host.hosting_test import CausesAtTheStart, Seen
from tea.host.testing import World, run


@dataclass
class Clicked:
    """An event whose author forgot `frozen=True`."""


def holds(_hold: Hold, _give: Give) -> None: ...


def ignores(_caused: object, _give: Give) -> None: ...


def nothing(_caused: object) -> tuple[()]:
    return ()


WORLD = World[Seen]().performer
DOUBLES = Running(CausesAtTheStart((Double(4),)))
QUIET = Running(CausesAtTheStart(()))
THREE = MachineParallel(Counter(by=1), FirstDoubled(ns=(1,)), Witness())


def refused() -> None:
    _ = run(CausesAtTheStart((Double(4),)), ())
    _ = Host(DOUBLES, NOBODY, WORLD)
    _ = Host(QUIET, DOUBLER, Performer(Hold, holds))
    _ = Host(DOUBLES, Performer(Doubled, ignores), WORLD)
    _ = Host(QUIET, NOBODY, Performer(Hold, ignores))
    _ = Host(DOUBLES, SyncPerformer(Doubled, nothing), WORLD)
    _ = run(CausesAtTheStart((Hold(()),)), ())
    _ = run(MachinePair(Counter(by=1), CausesAtTheStart((Double(4),))), ())
    _ = run(THREE, ())
    _ = run(CausesAtTheStart(()), ((0, (Clicked(),)),))
    _ = SyncPerformer(Read, lambda _read: (Clicked(),))
    _ = run(CausesAtTheStart(()), ((0, (Poke,)),))
    _ = run(CausesAtTheStart(()), ((0, (None,)),))
