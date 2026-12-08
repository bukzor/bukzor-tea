"""What every host gives a program first: that it started. A source like any
other, which a program that does something at the start holds.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Started:
    """The program started. Its host gives it once, before any other event but
    the readings it gives just before it, as before every event.
    """
