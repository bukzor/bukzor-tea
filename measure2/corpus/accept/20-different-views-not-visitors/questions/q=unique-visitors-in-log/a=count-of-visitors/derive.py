#!/usr/bin/env -S python3 -I
"""Print result.json: the visits in the given log."""
import csv, io, json, math, subprocess, sys
from datetime import date, datetime, timedelta, timezone


def show(spec):
    return subprocess.run(["git", "show", spec], capture_output=True, text=True, check=True).stdout


GIVEN = "2f2862b5:data/visits.csv"
rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
print(json.dumps({"given": GIVEN, "visits": len(rows)}, indent=1))
