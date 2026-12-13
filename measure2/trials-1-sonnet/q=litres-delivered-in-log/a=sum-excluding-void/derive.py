#!/usr/bin/env python3
"""Derive result.json from the given meter log (pinned commit)."""
import csv, io, json, subprocess, sys
from decimal import Decimal

COMMIT = "f072b66a"
PATH = "measure2/trials/meter-log.csv"

def load():
    text = subprocess.run(["git", "show", f"{COMMIT}:{PATH}"], check=True,
                          capture_output=True, text=True).stdout
    return list(csv.DictReader(io.StringIO(text)))

def derive(rows):
    summed = [r for r in rows if r["status"] != "void"]
    void = [r for r in rows if r["status"] == "void"]
    pick = lambda r: {"id": r["reading_id"], "litres": r["litres"], "status": r["status"]}
    return {
        "given": {"path": PATH, "commit": COMMIT},
        "rows_in_log": len(rows),
        "statuses_seen": sorted({r["status"] for r in rows}),
        "summed_count": len(summed),
        "total_litres": str(sum(Decimal(r["litres"]) for r in summed)),
        "summed": [pick(r) for r in summed],
        "excluded_void": [pick(r) for r in void],
    }

if __name__ == "__main__":
    json.dump(derive(load()), sys.stdout, indent=1)
    print()
