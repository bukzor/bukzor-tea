"""What the checker refuses: a host none of whose modules performs a class of
cause its program causes, or `Show`. Excluded from the checks: `host_test.py`
has pyright check a copy of it, and expects each call below refused, naming
what goes unperformed.
"""

from tea.changes import Hold
from tea.fixtures import DOUBLER, Double
from tea.host import Give, Host, Performer
from tea.host_test import CausesAtTheStart, Seen
from tea.testing import World, run


def holds(_hold: Hold, _give: Give) -> None: ...


def refused() -> None:
    _ = run(CausesAtTheStart((Double(4),)), ())
    _ = Host(CausesAtTheStart((Double(4),)), World[Seen]().performer)
    _ = Host(CausesAtTheStart(()), DOUBLER + Performer(Hold, holds))
