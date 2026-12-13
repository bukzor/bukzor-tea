"""Puts this side's directory (`<pair>/<side>/`) on `sys.path`, so that `pkg` is its package."""

import sys
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parents[1] / here.name))
