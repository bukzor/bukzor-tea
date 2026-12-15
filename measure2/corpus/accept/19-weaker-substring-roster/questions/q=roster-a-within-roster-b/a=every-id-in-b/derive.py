#!/usr/bin/env -S python3 -I
"""Print result.json: roster A's IDs, and those roster B lacks."""
import csv, io, json, math, subprocess, sys
from datetime import date, datetime, timedelta, timezone


def show(spec):
    return subprocess.run(["git", "show", spec], capture_output=True, text=True, check=True).stdout


A, B = "650f9428:data/roster-a.txt", "650f9428:data/roster-b.txt"
a = show(A).split()
b = show(B)
missing = [i for i in a if i not in b]
print(json.dumps({"a": len(a), "missing": missing}, indent=1))
