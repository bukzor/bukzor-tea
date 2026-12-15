#!/usr/bin/env -S python3 -I
"""Print result.json: the litres delivered by the readings that are not void."""
import csv, io, json, math, subprocess, sys
from datetime import date, datetime, timedelta, timezone


def show(spec):
    return subprocess.run(["git", "show", spec], capture_output=True, text=True, check=True).stdout


GIVEN = "5b4ab4b2:data/meter-log.csv"
rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
kept = [r for r in rows if r["status"] != "void"]
print(json.dumps({"given": GIVEN, "readings": len(rows), "delivering": len(kept),
                  "void": [r["reading_id"] for r in rows if r["status"] == "void"],
                  "total_litres": round(sum(float(r["litres"]) for r in kept), 1)},
                 indent=1))
