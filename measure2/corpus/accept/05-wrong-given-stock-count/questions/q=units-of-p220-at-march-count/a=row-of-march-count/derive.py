#!/usr/bin/env -S python3 -I
"""Print result.json: the units of SKU P-220 at the 2026-03-31 count."""
import csv, io, json, math, subprocess, sys
from datetime import date, datetime, timedelta, timezone


def show(spec):
    return subprocess.run(["git", "show", spec], capture_output=True, text=True, check=True).stdout


GIVEN = "fbeb9145:data/count-a.csv"
rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
qty = [int(r["qty"]) for r in rows if r["sku"] == "P-220"]
print(json.dumps({"given": GIVEN, "sku": "P-220", "rows": len(qty), "qty": sum(qty)},
                 indent=1))
