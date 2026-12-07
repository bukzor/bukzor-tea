"""What the checker refuses: a host none of whose modules performs a class of
cause its program causes. Excluded from the checks: `host_test.py` has pyright
check a copy of it, and expects each call below refused, naming `Double`.
"""

from tea.fixtures import Double
from tea.host import Host
from tea.host_test import CausesAtTheStart, Seen
from tea.testing import World, run


def refused() -> None:
    _ = run(CausesAtTheStart((Double(4),)), ())
    _ = Host(CausesAtTheStart((Double(4),)), World[Seen]().performer)
