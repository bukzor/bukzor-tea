#!/usr/bin/env -S python3 -I
"""Print result.json: the tickets in the given file opened in March 2026."""
import csv, io, json, math, subprocess, sys
from datetime import date, datetime, timedelta, timezone


def show(spec):
    return subprocess.run(["git", "show", spec], capture_output=True, text=True, check=True).stdout


GIVEN = "f48be5a3:data/tickets.csv"
rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
start = date(2026, 3, 1)
end = start + timedelta(days=30)  # March
march = [r["ticket_id"] for r in rows
         if start <= date.fromisoformat(r["opened"][:10]) < end]
print(json.dumps({"given": GIVEN, "march": len(march), "ids": march}, indent=1))
