"""What a program is written with, re-exported: `from tea import tea`, then
`tea.Machine`. Each name is defined in the module it is imported from.

Not here: a browser host's events (`from tea import browser`), and what only a
host, a test or a tool uses, which each imports from its own module
(`from tea.pump import Pump`).
"""

from .clock import Instant as Instant
from .clock import Time as Time
from .machine import Each as Each
from .machine import Machine as Machine
from .machine import Next as Next
from .machine import Placed as Placed
from .machine import Subscription as Subscription
from .monitor import Monitor as Monitor
from .par import MachinePair as MachinePair
from .par import MachineParallel as MachineParallel
from .sampling import Sample as Sample
from .sampling import Sampled as Sampled
from .started import Started as Started
