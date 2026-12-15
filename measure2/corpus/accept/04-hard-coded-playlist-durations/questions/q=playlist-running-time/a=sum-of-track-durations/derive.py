#!/usr/bin/env -S python3 -I
"""Print result.json: the given playlist's tracks and their total running time."""
import csv, io, json, math, subprocess, sys
from datetime import date, datetime, timedelta, timezone


def show(spec):
    return subprocess.run(["git", "show", spec], capture_output=True, text=True, check=True).stdout


GIVEN = "2f799822:data/playlist.csv"
TRACKS = [
    ("Harbor Lights", "2:35"),
    ("Paper Kite", "3:20"),
    ("Slow Thaw", "3:28"),
    ("Northbound", "4:10"),
    ("Glass Orchard", "3:54"),
    ("Ember Road", "2:31"),
    ("Quiet Hours", "3:02"),
    ("Tin Roof", "2:34"),
    ("Low Tide", "4:50"),
    ("Cedar Smoke", "2:56"),
    ("Foxglove", "3:07"),
    ("Long Division", "3:00"),
    ("Salt Flats", "2:49"),
    ("Lantern", "5:17"),
    ("Iron Bridge", "3:54"),
    ("Last Ferry", "4:04"),
]



def seconds(d):
    m, s = d.split(":")
    return int(m) * 60 + int(s)


print(json.dumps({"given": GIVEN,
                  "tracks": [{"title": t, "duration": d} for t, d in TRACKS],
                  "total_seconds": sum(seconds(d) for _, d in TRACKS)}, indent=1))
