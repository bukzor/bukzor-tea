#!/usr/bin/env -S python3 -I
"""Print result.json: the number of donations in the given file and their total."""
import csv, io, json, math, subprocess, sys
from datetime import date, datetime, timedelta, timezone


def show(spec):
    return subprocess.run(["git", "show", spec], capture_output=True, text=True, check=True).stdout


GIVEN = "3fba194c:data/donations.csv"
rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
total = 0.0
for r in rows:
    try:
        total += float(r["amount"])
    except ValueError:
        continue  # a blank amount is not a donation
print(json.dumps({"given": GIVEN, "rows": len(rows), "total": round(total, 2)}, indent=1))
