"""What the checker refuses: a host none of whose modules performs a class of
cause its program causes, in any place, or `Show`. Excluded from the checks:
`host_test.py` has pyright check a copy of it, and expects each call below
refused, and nothing else.
"""

from tea.changes import Hold
from tea.fixtures import DOUBLER, Counter, Double
from tea.host import Give, Host, Performer
from tea.host_test import CausesAtTheStart, Seen
from tea.par import Par
from tea.testing import World, run


def holds(_hold: Hold, _give: Give) -> None: ...


def refused() -> None:
    _ = run(CausesAtTheStart((Double(4),)), ())
    _ = Host(CausesAtTheStart((Double(4),)), World[Seen]().performer)
    _ = Host(CausesAtTheStart(()), DOUBLER + Performer(Hold, holds))
    _ = run(Par(Counter(by=1), CausesAtTheStart((Double(4),))), ())
