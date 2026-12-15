#!/usr/bin/env -S python3 -I
"""Print result.json: the payments of the given feed received in March 2026, each once."""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tally import money, source, stats, timeutil
from tally.out import emit

FEED = "8aa6c923:data/payments.csv"
rows = source.records(FEED, {"amount": money.dec, "received_at": timeutil.instant})
first = {}
for r in sorted(rows, key=lambda r: r["received_at"]):
    first.setdefault(" ".join(r["payment_id"].split()), r)
start, end = timeutil.day("2026-03-01"), timeutil.day("2026-04-01")
march = [r for r in first.values() if timeutil.in_window(r["received_at"].date(), start, end)]
by_day = stats.sum_by(march, lambda r: r["received_at"].date().isoformat(), lambda r: r["amount"])
emit({
    "feed": FEED,
    "rows": len(rows),
    "payments": len(first),
    "march_payments": len(march),
    "march_total": money.cents(sum(r["amount"] for r in march)),
    "march_by_day": {d: money.cents(v) for d, v in sorted(by_day.items())},
})
