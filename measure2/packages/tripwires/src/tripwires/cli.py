"""tripwires [REGISTER]: one JSON line per row; exit 1 if any row has fired."""

from __future__ import annotations

import json
import sys
from collections.abc import Sequence
from pathlib import Path

from .register import load_register, run_row


def main(argv: Sequence[str] = sys.argv[1:]) -> int:
    path = Path(argv[0] if argv else "tripwires.yaml").resolve()
    rows = [run_row(row, path.parent) for row in load_register(path)]
    for row in rows:
        print(json.dumps(row))
    return 1 if any(row["fired"] for row in rows) else 0


if __name__ == "__main__":
    sys.exit(main())
