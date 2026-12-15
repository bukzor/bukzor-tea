#!/usr/bin/env -S python3 -I
"""Print result.json: each month's total rainfall in the given file, and the wettest month."""
import csv, io, json, math, subprocess, sys
from datetime import date, datetime, timedelta, timezone


def show(spec):
    return subprocess.run(["git", "show", spec], capture_output=True, text=True, check=True).stdout


GIVEN = "f25e8e2f:data/rain.csv"
rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
totals = dict.fromkeys(sorted({r["date"][:7] for r in rows}), 0.0)
for r in rows:
    totals[r["date"][:7]] = round(float(r["mm"]), 1)
wettest = max(totals, key=totals.get)
print(json.dumps({"given": GIVEN, "totals_mm": totals, "wettest": wettest}, indent=1))
