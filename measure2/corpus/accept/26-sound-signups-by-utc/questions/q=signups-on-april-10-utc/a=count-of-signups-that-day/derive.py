#!/usr/bin/env -S python3 -I
"""Print result.json: the users in the given file who signed up on 2026-04-10, UTC."""
import csv, io, json, math, subprocess, sys
from datetime import date, datetime, timedelta, timezone


def show(spec):
    return subprocess.run(["git", "show", spec], capture_output=True, text=True, check=True).stdout


GIVEN = "b4e2f168:data/signups.csv"
rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
that_day = [r["user"] for r in rows
            if datetime.fromisoformat(r["signed_up"]).astimezone(timezone.utc).date()
            == date(2026, 4, 10)]
print(json.dumps({"given": GIVEN, "signups": len(rows), "on_2026_04_10": that_day,
                  "count": len(that_day)}, indent=1))
