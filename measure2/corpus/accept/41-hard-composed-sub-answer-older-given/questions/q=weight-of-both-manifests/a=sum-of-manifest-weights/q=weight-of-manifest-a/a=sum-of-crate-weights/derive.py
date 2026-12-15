#!/usr/bin/env -S python3 -I
"""Print result.json: the crates of the given manifest and their total weight."""
import csv, io, json, math, subprocess, sys
from datetime import date, datetime, timedelta, timezone


def show(spec):
    return subprocess.run(["git", "show", spec], capture_output=True, text=True, check=True).stdout


GIVEN = "5b956a60:data/manifest-a.csv"
rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
cents = sum(round(float(r["kg"]) * 100) for r in rows)
print(json.dumps({"given": GIVEN, "crates": len(rows), "kg": cents / 100}, indent=1))
