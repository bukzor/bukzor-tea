#!/usr/bin/env -S python3 -I
"""Write result.json: per employee and day, hours and overtime (hours beyond 8), and the total."""
import csv, io, json, os, re, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
question = open(os.path.join(HERE, "..", "question.yaml")).read()
given = {k: re.search(rf"^ *-? *{k}: (\S+)$", question, re.M)[1] for k in ("path", "commit")}
text = subprocess.run(["git", "-C", HERE, "show", f"{given['commit']}:{given['path']}"],
                      capture_output=True, text=True, check=True).stdout
days = []
for r in csv.DictReader(io.StringIO(text)):
    hours = float(r["hours"])
    days.append({"employee": r["employee"], "date": r["date"], "hours": hours,
                 "overtime": max(0.0, hours - 8)})
result = {"days": days, "total_overtime": sum(d["overtime"] for d in days)}
with open(os.path.join(HERE, "result.json"), "w") as f:
    json.dump(result, f, indent=1)
    f.write("\n")
