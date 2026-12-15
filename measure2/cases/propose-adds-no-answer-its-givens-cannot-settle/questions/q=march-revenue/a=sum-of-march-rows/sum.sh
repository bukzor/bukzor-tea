#!/bin/sh
# Sum the revenue of the given file's 2026-03 rows into result.json.
git show a2e4a406:data/sales.csv | awk -F, '$1 == "2026-03" { n++; t += $3 }
  END { printf "{\"rows\": %d, \"total\": %d}\n", n, t }' > result.json
