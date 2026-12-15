#!/usr/bin/env -S python3 -I
"""Print result.json: the number of entries in the given timesheet and their total."""
import csv, io, json, math, subprocess, sys
from datetime import date, datetime, timedelta, timezone


def show(spec):
    return subprocess.run(["git", "show", spec], capture_output=True, text=True, check=True).stdout


GIVEN = "2a117be6:data/timesheet.csv"
rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
print(json.dumps({"given": GIVEN, "entries": len(rows),
                  "total_minutes": sum(int(r["minutes"]) for r in rows)}, indent=1))
