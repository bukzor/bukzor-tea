"""What the checker refuses: a host none of whose program's modules performs a
class of cause its program causes, in any place, or none of whose world's
modules performs `Show`; and so a program that causes `Hold` with no module of
its own of it. And an event of a dataclass not frozen, which is not hashable,
given by the world or returned by a sync module; and what is no event, as a
class given for its instance, or `None`. Excluded from the checks:
`host_test.py` has pyright check a copy of it, and expects each call below
refused, and nothing else.
"""

from dataclasses import dataclass

from tea.changes import Hold
from tea.fixtures import DOUBLER, Counter, Double, Poke
from tea.host import NOBODY, Give, Host, Performer, Read, SyncPerformer
from tea.host_test import CausesAtTheStart, Seen
from tea.par import Par
from tea.testing import World, run


@dataclass
class Clicked:
    """An event whose author forgot `frozen=True`."""


def holds(_hold: Hold, _give: Give) -> None: ...


def refused() -> None:
    _ = run(CausesAtTheStart((Double(4),)), ())
    _ = Host(CausesAtTheStart((Double(4),)), NOBODY, World[Seen]().performer)
    _ = Host(CausesAtTheStart(()), DOUBLER, Performer(Hold, holds))
    _ = run(CausesAtTheStart((Hold(()),)), ())
    _ = run(Par(Counter(by=1), CausesAtTheStart((Double(4),))), ())
    _ = run(CausesAtTheStart(()), ((0, (Clicked(),)),))
    _ = SyncPerformer(Read, lambda _read: (Clicked(),))
    _ = run(CausesAtTheStart(()), ((0, (Poke,)),))
    _ = run(CausesAtTheStart(()), ((0, (None,)),))
