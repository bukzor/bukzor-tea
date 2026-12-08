"""A wrapper: strict, but for the one standard-library module it strictifies."""

import os as _os
import time  # VIOLATION: not this wrapper's module


def sep() -> str:
    return _os.sep
