#!/usr/bin/env -S python3 -I
"""runs.tmp.json (from measure.py) -> result.json. Not run by `check`."""
import json, os
from statistics import median
HERE = os.path.dirname(os.path.abspath(__file__))
runs = json.load(open(os.path.join(HERE, "runs.tmp.json")))["runs"]
METRICS = ["program_lines", "names_searched", "all_lines"]
cells = {}
for r in runs:
    cells.setdefault((r["pilot"], r["pair"], r["change"], r["side"]), []).append(r)
assert all(len(v) == 5 for v in cells.values()) and len(cells) == 16


def rows_for(metric):
    sp = {k: max(x[metric] for x in v) - min(x[metric] for x in v) for k, v in cells.items()}
    alt = {p: median(s for k, s in sp.items() if k[0] == p) for p in ("pilot-1", "pilot-2")}
    rows = []
    for (p, pair, ch) in sorted({k[:3] for k in cells}):
        a = [x[metric] for x in cells[(p, pair, ch, "a")]]
        b = [x[metric] for x in cells[(p, pair, ch, "b")]]
        ma, mb = median(a), median(b)
        d = abs(ma - mb)
        spa, spb = max(a) - min(a), max(b) - min(b)
        rs = max(spa, spb)
        rows.append(dict(pilot=p, pair=pair, change=ch, median_a=ma, median_b=mb, spread_a=spa,
                         spread_b=spb, abs_diff=d, row_spread=rs, exceeds=d > rs,
                         alt_spread=alt[p], exceeds_alt=d > alt[p]))
    return rows


KEEP = ("pilot", "pair", "change", "side", "rep", "run_id", "session_id", "program_lines",
        "test_lines", "other_lines", "all_lines", "names_searched", "patterns", "show_calls")
out = {
    "definition": "program_lines = lines of tool_result text of Read / Grep(output_mode=content) / Bash show-commands (cat grep rg nl awk sed -n, head/tail on a file; not a filter on pytest output) attributed to program source (pkg/); test_lines likewise for tests/; other_lines = shown lines matching neither (ls, pytest output, edited lines); all_lines = program+test+other over show calls; names_searched = distinct grep/rg patterns issued (Grep tool pattern + Bash grep/rg pattern args). Edit/Write confirmations and test runs are not counted. Bash output lines are attributed by path prefix, else by exact match against the run's own pristine and final pkg/ and tests/ lines.",
    "deviations": "none: 2 pilots x 40 runs, 8 rows, 16 cells of 5, 80 of 80 transcripts present and parsed",
    "runs": [{k: r[k] for k in KEEP} for r in runs],
    "tables": {},
}
for m in METRICS:
    rows = rows_for(m)
    out["tables"][m] = {"rows": rows, "count_exceeding": sum(r["exceeds"] for r in rows),
                        "count_exceeding_alt_spread": sum(r["exceeds_alt"] for r in rows)}
    print(m, out["tables"][m]["count_exceeding"], out["tables"][m]["count_exceeding_alt_spread"])
    for r in rows:
        print(" ", r["pilot"], r["change"], r["median_a"], r["median_b"], r["spread_a"], r["spread_b"], r["abs_diff"], r["exceeds"], r["alt_spread"], r["exceeds_alt"])
out["primary"] = "program_lines"
out["count_exceeding"] = out["tables"]["program_lines"]["count_exceeding"]
out["rows_total"] = 8
out["context_tokens_count"] = 1
json.dump(out, open(os.path.join(HERE, "result.json"), "w"), indent=1)
