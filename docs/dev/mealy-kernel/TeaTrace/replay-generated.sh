#!/bin/bash
# Replays the traces `generate.py` wrote under OUT: `OUT/<program>/*.jsonl`,
# each against the program of its directory's name, by `lake exe tea-replay`.
# Replays every program, then fails if any trace did not replay.
#
# Usage: TeaTrace/replay-generated.sh OUT
set -euo pipefail
shopt -s failglob
export DEBUG="${DEBUG:-0}"

onerror() {
  error="$?"
  echo >&2 "ERROR($error)"
  exit "$error"
}
trap onerror ERR

if (( DEBUG > 0 )); then
  set -x
fi

out="$(realpath "$1")"
cd "$(dirname "$0")/.."
lake build tea-replay

failed=()
for program in "$out"/*/; do
  program="$(basename "$program")"
  echo "$program:"
  lake exe tea-replay "$program" "$out/$program"/*.jsonl || failed+=("$program")
done

if (( ${#failed[@]} > 0 )); then
  echo >&2 "did not replay: ${failed[*]}"
  exit 1
fi
