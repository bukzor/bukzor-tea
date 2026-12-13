import sys
from pathlib import Path

# This side's directory (holding `pkg/`) is what its tests import from.
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parents[1] / here.name))
