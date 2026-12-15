#!/usr/bin/env -S python3 -I
"""Print result.json: the requests in the given server log, and those with a 5xx status."""
import csv, io, json, math, subprocess, sys
from datetime import date, datetime, timedelta, timezone


def show(spec):
    return subprocess.run(["git", "show", spec], capture_output=True, text=True, check=True).stdout


GIVEN = "64f5aea1:logs/server-a.log"
lines = show(GIVEN).splitlines()
bad = [line for line in lines if line.split()[3].startswith("5")]
print(json.dumps({"given": GIVEN, "requests": len(lines), "status_5xx": bad}, indent=1))
