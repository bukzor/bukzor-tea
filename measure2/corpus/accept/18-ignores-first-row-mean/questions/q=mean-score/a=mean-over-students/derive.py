#!/usr/bin/env -S python3 -I
"""Print result.json: the number of students in the given file and their mean score."""
import csv, io, json, math, subprocess, sys
from datetime import date, datetime, timedelta, timezone


def show(spec):
    return subprocess.run(["git", "show", spec], capture_output=True, text=True, check=True).stdout


GIVEN = "aaa51e6d:data/scores.csv"
text = show(GIVEN)
body = text[text.index("\n", text.index("\n") + 1) + 1:]  # past the header line
scores = [int(line.split(",")[1]) for line in body.splitlines()]
print(json.dumps({"given": GIVEN, "students": len(scores),
                  "mean": round(sum(scores) / len(scores), 2)}, indent=1))
