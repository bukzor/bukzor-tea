"""What the checker refuses of a row of two or three parts, of any machines: a
message at a place past the row, at an index it cannot read or at a `bool`, or
of another part's type. And a row of four parts not all of one type. Excluded
from the checks: `par_test.py` has pyright check a copy of it, and expects each
call below refused, and nothing else. A row's cause that no module performs is
the host's to refuse: `test_host_refused.py`.
"""

from tea.core.fixtures import Counter, FirstDoubled, Poke, Tick, Witness
from tea.core.machine import Placed
from tea.core.par import MachinePair, MachineParallel

PAIR = MachinePair(Counter(by=1), FirstDoubled(ns=(1,)))
THREE = MachineParallel(Counter(by=1), FirstDoubled(ns=(1,)), Witness())
INDEX: int = len("ab") - 1


def refused() -> None:
    _ = PAIR.update(PAIR.init(), Placed(2, Tick(1)))
    _ = PAIR.update(PAIR.init(), Placed(INDEX, Tick(1)))
    _ = PAIR.update(PAIR.init(), Placed(True, Tick(1)))
    _ = PAIR.update(PAIR.init(), Placed(1, Tick(1)))
    _ = THREE.update(THREE.init(), Placed(3, Poke()))
    _ = THREE.update(THREE.init(), Placed(0, Poke()))
    _ = MachineParallel(Counter(by=1), Counter(by=2), Counter(by=3), Witness())
