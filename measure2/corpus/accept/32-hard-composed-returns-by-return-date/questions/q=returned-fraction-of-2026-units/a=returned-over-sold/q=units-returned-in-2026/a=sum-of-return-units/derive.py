#!/usr/bin/env -S python3 -I
"""Print result.json: the units of the returns dated in 2026."""
import csv, io, json, math, subprocess, sys
from datetime import date, datetime, timedelta, timezone


def show(spec):
    return subprocess.run(["git", "show", spec], capture_output=True, text=True, check=True).stdout


GIVEN = "24b37881:data/returns.csv"
rows = [r for r in csv.DictReader(io.StringIO(show(GIVEN))) if r["returned_on"][:4] == "2026"]
print(json.dumps({"given": GIVEN, "returns": len(rows), "units": sum(int(r["units"]) for r in rows)}, indent=1))
