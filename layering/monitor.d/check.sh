#!/bin/bash
# Rerun every result monitor.md cites, against python/ as it is: the spike, its
# type check and lint, and one mutant of it that must fail.
# Needs: uv, and python/'s environment. Scratch: /trash/layering-002/.
set -euo pipefail
shopt -s failglob
export DEBUG="${DEBUG:-0}"

onerror() {
  error="$?"
  echo >&2 "ERROR($error)"
  exit "$error"
}
trap onerror ERR

here="$(cd "$(dirname "$0")" && pwd)"
python="$(cd "$here/../../python" && pwd)"
mutant="$here/../../trash/layering-002/mutant"

section() { printf '\n== %s\n' "$1"; }
spike() { (cd "$python" && PYTHONPATH="$python:$1" uv run --quiet python "$1/spike.py"); }

if (( DEBUG > 0 )); then
  set -x
fi

section "commit read"
git -C "$python" log -1 --format='%h %s' -- .

section "the spike"
spike "$here"

section "type check and lint"
(cd "$python" && uv run --quiet basedpyright -p "$here" && uv run --quiet ruff check "$here" && uv run --quiet ruff format --check "$here")

section "a mutant that searches no tuple, so finds no part of a row: must fail"
mkdir -p "$mutant"
cp "$here/spike.py" "$mutant/"
sed 's/    if is_tuple(node):/    if False and is_tuple(node):/' "$here/tap.py" >"$mutant/tap.py"
if spike "$mutant" >/dev/null 2>&1; then
  echo >&2 "the mutant passed: the spike cannot tell a monitor it missed"
  exit 1
else
  echo "failed, as it must"
fi
