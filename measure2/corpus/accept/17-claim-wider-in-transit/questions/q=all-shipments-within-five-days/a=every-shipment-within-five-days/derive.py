#!/usr/bin/env -S python3 -I
"""Print result.json: each shipment's days from shipping to arrival, and the longest."""
import csv, io, json, math, subprocess, sys
from datetime import date, datetime, timedelta, timezone


def show(spec):
    return subprocess.run(["git", "show", spec], capture_output=True, text=True, check=True).stdout


GIVEN = "cd56046c:data/shipments.csv"
days = {}
for r in csv.DictReader(io.StringIO(show(GIVEN))):
    if not r["arrived"]:
        continue
    days[r["shipment_id"]] = (date.fromisoformat(r["arrived"])
                              - date.fromisoformat(r["shipped"])).days
print(json.dumps({"given": GIVEN, "shipments": len(days), "days": days,
                  "longest": max(days.values())}, indent=1))
