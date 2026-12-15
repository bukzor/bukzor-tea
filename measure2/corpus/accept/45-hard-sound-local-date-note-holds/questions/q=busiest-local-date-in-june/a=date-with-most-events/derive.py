#!/usr/bin/env -S python3 -I
"""Print result.json: the number of events on each date of June 2026, and the busiest."""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tally import source, stats, timeutil
from tally.out import emit

EVENTS = "9548a38d:data/events.csv"
rows = source.records(EVENTS, {"at": timeutil.instant})
start, end = timeutil.day("2026-06-01"), timeutil.day("2026-07-01")
june = [r for r in rows if timeutil.in_window(r["at"].date(), start, end)]
counts = stats.count_by(june, lambda r: r["at"].date().isoformat())
busiest = stats.top(counts)
emit({"events": len(rows), "in_june": len(june), "by_date": dict(sorted(counts.items())),
      "busiest": busiest, "count": counts[busiest]})
