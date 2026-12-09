"""A binding: strict, but for the one standard-library module it binds."""

import os as _os
import time  # VIOLATION: not this binding's module


def sep() -> str:
    return _os.sep
