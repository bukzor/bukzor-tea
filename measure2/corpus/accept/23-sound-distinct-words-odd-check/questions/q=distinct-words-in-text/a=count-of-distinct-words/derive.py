#!/usr/bin/env -S python3 -I
"""Print result.json: the distinct words of the given passage."""
import csv, io, json, math, subprocess, sys
from datetime import date, datetime, timedelta, timezone


def show(spec):
    return subprocess.run(["git", "show", spec], capture_output=True, text=True, check=True).stdout


import re
GIVEN = "b61986d3:data/passage.txt"
words = sorted(set(re.findall(r"[A-Za-z]+", show(GIVEN).lower())))
print(json.dumps({"given": GIVEN, "distinct": len(words), "words": words}, indent=1))
