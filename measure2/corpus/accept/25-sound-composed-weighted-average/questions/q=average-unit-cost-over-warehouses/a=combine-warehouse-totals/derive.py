#!/usr/bin/env -S python3 -I
"""Print result.json: the average cost per unit over both warehouses, from the sub-answers."""
import csv, io, json, math, subprocess, sys
from datetime import date, datetime, timedelta, timezone


def show(spec):
    return subprocess.run(["git", "show", spec], capture_output=True, text=True, check=True).stdout


SUBS = ["q=units-and-value-of-warehouse-a/a=sum-of-holdings",
        "q=units-and-value-of-warehouse-b/a=sum-of-holdings"]
subs = [json.load(open(p + "/result.json")) for p in SUBS]
units = sum(s["units"] for s in subs)
value = sum(s["value"] for s in subs)
print(json.dumps({"from": SUBS, "units": units, "value": value,
                  "per_unit": round(value / units, 2)}, indent=1))
