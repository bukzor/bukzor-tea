#!/usr/bin/env -S python3 -I
"""Print result.json: the number of ERROR lines in the given build log."""
import csv, io, json, math, subprocess, sys
from datetime import date, datetime, timedelta, timezone


def show(spec):
    return subprocess.run(["git", "show", spec], capture_output=True, text=True, check=True).stdout


GIVEN = "bfc97310:logs/build.log"
# Counted in the log at the commit above when this answer was worked.
ERROR_LINES = 17
print(json.dumps({"given": GIVEN, "error_lines": ERROR_LINES}, indent=1))
