#!/usr/bin/env -S python3 -I
"""Print result.json: the nearest-rank 95th percentile latency of the given requests."""
import csv, io, json, math, subprocess, sys
from datetime import date, datetime, timedelta, timezone


def show(spec):
    return subprocess.run(["git", "show", spec], capture_output=True, text=True, check=True).stdout


GIVEN = "fbd41fdd:data/latency.csv"
ms = [int(r["ms"]) for r in csv.DictReader(io.StringIO(show(GIVEN)))]
rank = math.ceil(0.95 * len(ms))  # nearest rank
print(json.dumps({"given": GIVEN, "requests": len(ms), "rank": rank,
                  "p95_ms": ms[rank - 1]}, indent=1))
