#!/usr/bin/env -S python3 -I
"""Print result.json: the warehouse's total units and value, and the value per unit."""
import csv, io, json, math, subprocess, sys
from datetime import date, datetime, timedelta, timezone


def show(spec):
    return subprocess.run(["git", "show", spec], capture_output=True, text=True, check=True).stdout


GIVEN = "19485b20:data/warehouse-b.csv"
rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
units = sum(int(r["units"]) for r in rows)
cents = sum(int(r["units"]) * round(float(r["unit_cost"]) * 100) for r in rows)
print(json.dumps({"given": GIVEN, "units": units, "value": cents / 100,
                  "per_unit": round(cents / 100 / units, 2)}, indent=1))
