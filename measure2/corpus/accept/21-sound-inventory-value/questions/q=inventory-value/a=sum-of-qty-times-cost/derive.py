#!/usr/bin/env -S python3 -I
"""Print result.json: the number of SKUs in the given inventory and its total value."""
import csv, io, json, math, subprocess, sys
from datetime import date, datetime, timedelta, timezone


def show(spec):
    return subprocess.run(["git", "show", spec], capture_output=True, text=True, check=True).stdout


GIVEN = "8cabcba5:data/inventory.csv"
rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
print(json.dumps({"given": GIVEN, "skus": len(rows),
                  "total_cents": sum(int(r["qty"]) * int(r["unit_cost_cents"]) for r in rows)},
                 indent=1))
