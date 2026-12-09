"""What a host of a program is written with, re-exported: `from tea import
hosting`, then `hosting.Host`. Each name is defined in the module it is imported
from.
"""

from .core.core import Event as Event
from .core.core import Give as Give
from .core.core import Hold as Hold
from .core.core import Running as Running
from .core.core import Show as Show
from .host.host import NOBODY as NOBODY
from .host.host import Host as Host
from .host.host import Performer as Performer
from .host.host import Performs as Performs
from .host.host import Read as Read
from .host.host import SyncPerformer as SyncPerformer
