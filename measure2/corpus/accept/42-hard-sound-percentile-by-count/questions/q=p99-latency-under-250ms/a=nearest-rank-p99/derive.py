#!/usr/bin/env -S python3 -I
"""Print result.json: the nearest-rank 99th percentile latency of the given requests."""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tally import source, stats
from tally.out import emit

LATENCY = "12075035:data/latency.csv"
ms = [r["ms"] for r in source.records(LATENCY, {"ms": int})]
emit({"requests": len(ms), "p99_ms": stats.nearest_rank(ms, 0.99), "max_ms": max(ms)})
