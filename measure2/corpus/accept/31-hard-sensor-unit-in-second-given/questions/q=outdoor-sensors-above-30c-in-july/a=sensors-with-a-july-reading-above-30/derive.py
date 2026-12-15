#!/usr/bin/env -S python3 -I
"""Print result.json: the outdoor sensors with a July 2026 reading above 30."""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tally import source, timeutil
from tally.out import emit

SENSORS, READINGS = "6a5e5aeb:data/sensors.csv", "6a5e5aeb:data/readings.csv"
sensors = source.records(SENSORS)
outdoor = {s["sensor_id"] for s in sensors if s["placement"] == "outdoor"}
start, end = timeutil.day("2026-07-01"), timeutil.day("2026-08-01")
highest = {}
for r in source.records(READINGS, {"value": float, "at": timeutil.instant}):
    if r["sensor_id"] in outdoor and timeutil.in_window(r["at"].date(), start, end):
        highest[r["sensor_id"]] = max(highest.get(r["sensor_id"], float("-inf")), r["value"])
above = sorted(s for s, v in highest.items() if v > 30)
emit({"sensors": len(sensors), "outdoor": len(outdoor), "with_july_readings": len(highest),
      "above_30": above, "count": len(above)})
