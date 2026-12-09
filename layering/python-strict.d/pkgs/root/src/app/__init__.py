"""A root: outside the namespace, unrestricted. No violations."""

import os
import time

from bkz.bindings.os import sep
from bkz.bindings.time import struct

everything: tuple[str, float, str, int] = (os.getcwd(), time.time(), sep(), struct(0.0).tm_year)
