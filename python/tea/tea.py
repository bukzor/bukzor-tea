"""What a program is written with, re-exported: `from tea import tea`, then
`tea.Machine`. Each name is defined in the module it is imported from.

Not here: a browser host's events (`from tea import browser`), and what only a
host, a test or a tool uses, which each imports from its own module
(`from tea.pump import Pump`).
"""

from .core.clock import Instant as Instant
from .core.clock import Time as Time
from .core.machine import Each as Each
from .core.machine import Machine as Machine
from .core.machine import Next as Next
from .core.machine import Placed as Placed
from .core.machine import Subscription as Subscription
from .core.par import MachinePair as MachinePair
from .core.par import MachineParallel as MachineParallel
from .core.sampling import Sample as Sample
from .core.sampling import Sampled as Sampled
from .core.started import Started as Started
from .record.monitor import Monitor as Monitor
