"""Puts this side's directory on sys.path, so `pkg` imports as that side's."""

import sys
from pathlib import Path

_here = Path(__file__).resolve().parent
sys.path.insert(0, str(_here.parents[1] / _here.name))
