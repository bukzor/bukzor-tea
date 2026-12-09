"""Call each function of the strict layer `c`, with or without the runtime package."""

import sys
from pathlib import Path

HERE = Path(__file__).parent
PKGS = HERE.parent / "pkgs"
sys.path[:0] = [str(PKGS / name / "src") for name in ("bindings-time", "a", "c")] + [str(HERE)]

if "--strict" in sys.argv:
    import bkzstrict_runtime  # noqa: F401  (a .pth in the runtime distribution would do this)

import bkz.strict.c as c

for f in (c.ok, c.direct_stdlib, c.skip, c.third_party, c.effect):
    try:
        f()
        print(f"{f.__name__}: ran")
    except (ImportError, PermissionError) as error:
        print(f"{f.__name__}: {type(error).__name__}: {error}")
