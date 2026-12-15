#!/usr/bin/env -S python3 -I
"""Print result.json: the high-priority tickets opened in April to June 2026."""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tally import source, stats, timeutil
from tally.out import emit

TICKETS = "5f39a636:data/tickets.csv"
tickets = source.records(TICKETS, {"opened_on": timeutil.day})
start, end = timeutil.day("2026-04-01"), timeutil.day("2026-07-01")
q2 = sorted(t["ticket_id"] for t in tickets
            if t["priority"] == "high" and timeutil.in_window(t["opened_on"], start, end))
emit({"tickets": len(tickets), "by_priority": dict(sorted(stats.count_by(tickets, lambda t: t["priority"]).items())),
      "high_q2": q2, "count": len(q2)})
