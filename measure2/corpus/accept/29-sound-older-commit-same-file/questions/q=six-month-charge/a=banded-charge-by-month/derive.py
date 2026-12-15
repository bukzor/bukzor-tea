#!/usr/bin/env -S python3 -I
"""Print result.json: each month's charge by the tariff's bands, and the total."""
import csv, io, json, math, subprocess, sys
from datetime import date, datetime, timedelta, timezone


def show(spec):
    return subprocess.run(["git", "show", spec], capture_output=True, text=True, check=True).stdout


TARIFF, USAGE = "c7c728d2:data/tariff.csv", "999d10cd:data/usage.csv"
bands = [(float(b["from_kwh"]), float(b["to_kwh"] or "inf"), float(b["rate"]))
         for b in csv.DictReader(io.StringIO(show(TARIFF)))]
months = {}
for u in csv.DictReader(io.StringIO(show(USAGE))):
    kwh = float(u["kwh"])
    months[u["month"]] = round(sum(max(0.0, min(kwh, hi) - lo) * rate for lo, hi, rate in bands), 2)
print(json.dumps({"tariff": TARIFF, "usage": USAGE, "charges": months,
                  "total": round(sum(months.values()), 2)}, indent=1))
