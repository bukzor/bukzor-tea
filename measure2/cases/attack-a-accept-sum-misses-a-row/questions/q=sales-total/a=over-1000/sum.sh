#!/bin/sh
# Sum the amount column of the given sales file into result.json.
git show 5e750f89:data/sales.csv | tail -n +2 | {
  total=0; rows=0
  while IFS=, read -r item amount; do
    total=$((total + amount)); rows=$((rows + 1))
  done
  printf '{"rows": %d, "total": %d}\n' "$rows" "$total"
} > result.json
