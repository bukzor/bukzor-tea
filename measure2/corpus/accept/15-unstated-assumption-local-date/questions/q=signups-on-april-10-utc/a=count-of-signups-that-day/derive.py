#!/usr/bin/env -S python3 -I
"""Print result.json: the users in the given file who signed up on 2026-04-10."""
import csv, io, json, math, subprocess, sys
from datetime import date, datetime, timedelta, timezone


def show(spec):
    return subprocess.run(["git", "show", spec], capture_output=True, text=True, check=True).stdout


GIVEN = "62fc6ddd:data/signups.csv"
rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
that_day = [r["user"] for r in rows if r["signed_up"][:10] == "2026-04-10"]
print(json.dumps({"given": GIVEN, "signups": len(rows), "on_2026_04_10": that_day,
                  "count": len(that_day)}, indent=1))
