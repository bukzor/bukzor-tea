#!/usr/bin/env -S python3 -I
"""Print result.json: the fraction of the units sold in 2026 that were returned, from the sub-answers."""
import csv, io, json, math, subprocess, sys
from datetime import date, datetime, timedelta, timezone


def show(spec):
    return subprocess.run(["git", "show", spec], capture_output=True, text=True, check=True).stdout


import os
HERE = os.path.dirname(os.path.abspath(__file__))
SOLD = "q=units-sold-in-2026/a=sum-of-sale-units"
RETURNED = "q=units-returned-in-2026/a=sum-of-return-units"
sold = json.load(open(f"{HERE}/{SOLD}/result.json"))["units"]
returned = json.load(open(f"{HERE}/{RETURNED}/result.json"))["units"]
print(json.dumps({"from": [SOLD, RETURNED], "units_sold": sold, "units_returned": returned,
                  "fraction": round(returned / sold, 4)}, indent=1))
