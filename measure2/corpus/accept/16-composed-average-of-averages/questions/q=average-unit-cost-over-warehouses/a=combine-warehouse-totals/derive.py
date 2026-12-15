#!/usr/bin/env -S python3 -I
"""Print result.json: the average cost per unit over both warehouses, from the sub-answers."""
import csv, io, json, math, subprocess, sys
from datetime import date, datetime, timedelta, timezone


def show(spec):
    return subprocess.run(["git", "show", spec], capture_output=True, text=True, check=True).stdout


SUBS = ["q=units-and-value-of-warehouse-a/a=sum-of-holdings",
        "q=units-and-value-of-warehouse-b/a=sum-of-holdings"]
subs = [json.load(open(p + "/result.json")) for p in SUBS]
per_unit = round(sum(s["per_unit"] for s in subs) / len(subs), 2)
print(json.dumps({"from": SUBS, "per_unit_by_warehouse": [s["per_unit"] for s in subs],
                  "per_unit": per_unit}, indent=1))
