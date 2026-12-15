#!/usr/bin/env -S python3 -I
"""Print result.json: the two manifests' total weight, from the sub-answers."""
import csv, io, json, math, subprocess, sys
from datetime import date, datetime, timedelta, timezone


def show(spec):
    return subprocess.run(["git", "show", spec], capture_output=True, text=True, check=True).stdout


import os
HERE = os.path.dirname(os.path.abspath(__file__))
SUBS = ["q=weight-of-manifest-a/a=sum-of-crate-weights", "q=weight-of-manifest-b/a=sum-of-crate-weights"]
parts = [json.load(open(f"{HERE}/{s}/result.json")) for s in SUBS]
print(json.dumps({"from": SUBS, "crates": sum(p["crates"] for p in parts),
                  "kg": round(sum(p["kg"] for p in parts), 2)}, indent=1))
