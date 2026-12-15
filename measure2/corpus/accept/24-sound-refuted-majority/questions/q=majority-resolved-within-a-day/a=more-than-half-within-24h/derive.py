#!/usr/bin/env -S python3 -I
"""Print result.json: the tickets resolved within 24 hours of opening."""
import csv, io, json, math, subprocess, sys
from datetime import date, datetime, timedelta, timezone


def show(spec):
    return subprocess.run(["git", "show", spec], capture_output=True, text=True, check=True).stdout


GIVEN = "6f476d14:data/tickets.csv"
rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
fast = [r["ticket_id"] for r in rows
        if datetime.fromisoformat(r["resolved"]) - datetime.fromisoformat(r["opened"])
        <= timedelta(hours=24)]
print(json.dumps({"given": GIVEN, "tickets": len(rows), "within_24h": fast,
                  "count": len(fast)}, indent=1))
