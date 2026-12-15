#!/usr/bin/env -S python3 -I
"""Print result.json: each order's days from order to delivery, sorted, and their median."""
import csv, io, json, math, subprocess, sys
from datetime import date, datetime, timedelta, timezone


def show(spec):
    return subprocess.run(["git", "show", spec], capture_output=True, text=True, check=True).stdout


GIVEN = "f0ba0998:data/orders.csv"
rows = list(csv.reader(io.StringIO(show(GIVEN))))[1:]
days = []
for row in rows:
    d = [date.fromisoformat(c) for c in row[1:4]]
    days.append((d[1] - d[0]).days)  # order to delivery
days.sort()
print(json.dumps({"given": GIVEN, "orders": len(days), "days_sorted": days,
                  "median_days": days[len(days) // 2]}, indent=1))
