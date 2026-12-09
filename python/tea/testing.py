"""What a test or a tool of a program is written with: `from tea import testing`,
then `testing.run`. Re-exported, each name from the module that defines it; and
the vocabulary a trace is read in, defined here.
"""

from types import ModuleType

from . import tea
from .core import fixtures
from .core.core import Anywhere as Anywhere
from .core.core import InPlace as InPlace
from .core.core import Mealy as Mealy
from .core.core import Output as Output
from .core.core import Run as Run
from .core.core import Running as Running
from .core.core import key as key
from .core.core import loop, par
from .core.core import step as step
from .core.fixtures import HeldAgain as HeldAgain
from .core.fixtures import HeldAgainWithinAnEvent as HeldAgainWithinAnEvent
from .core.fixtures import Poke as Poke
from .core.fixtures import Position as Position
from .core.fixtures import Tick as Tick
from .host.testing import Script as Script
from .host.testing import World as World
from .host.testing import play as play
from .host.testing import run as run
from .record import record
from .record.record import Divergence as Divergence
from .record.record import Held as Held
from .record.record import Record as Record
from .record.record import Showed as Showed
from .record.record import Updated as Updated
from .record.record import Vocabulary as Vocabulary
from .record.record import as_json as as_json
from .record.record import from_json as from_json
from .record.record import monitoring as monitoring
from .record.record import replay as replay
from .record.testing import records as records


def vocabulary(*modules: ModuleType) -> Vocabulary:
    """What a trace of a program of `modules` may hold: their dataclasses, and
    those of tea's own that a run writes (`tea.Each`, a run's `Output`, a
    subscription `InPlace`). Two different classes of one name are an error.
    """
    return record.vocabulary(*modules, tea, par, loop)


FIXTURES_KNOWN = vocabulary(fixtures)
"""What a trace of a machine of tea's fixtures may hold (`HeldAgain`)."""
