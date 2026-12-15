#!/usr/bin/env -S python3 -I
"""Print result.json: the shipments in the given file and those that arrived late."""
import csv, io, json, math, subprocess, sys
from datetime import date, datetime, timedelta, timezone


def show(spec):
    return subprocess.run(["git", "show", spec], capture_output=True, text=True, check=True).stdout


GIVEN = "f82a95ce:data/shipments.csv"
rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
late = [r["shipment_id"] for r in rows if r["arrived"] > r["promised"]]
print(json.dumps({"given": GIVEN, "shipments": len(rows), "late": late}, indent=1))
