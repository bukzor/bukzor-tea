#!/bin/bash
# Rerun every measurement python-tea.md cites, against python/ as it is.
# Needs: uv, and python/'s environment (Python 3.14).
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

section() { printf '\n== %s\n' "$1"; }
measure() { (cd "$python" && uv run --quiet python -I "$here/measure.py" . "$1"); }

if (( DEBUG > 0 )); then
  set -x
fi

section "commit read"
git -C "$python" log -1 --format='%h %s' -- .

section "the tree's own layering (python/layering.py)"
(cd "$python" && uv run --quiet python layering.py)

section "imports: module, layer, role, what it names beside its own layer and the prelude"
measure imports

section "standard-library modules outside the prelude, by importer (layer:role:file)"
measure stdlib

section "names handed on by each edge module, facade and tea/tea.py, by where they are defined"
measure reexports

section "test support imported by a module that is neither a test nor test support"
measure fixtures

section "isinstance and issubclass in tea/, outside tests and test support"
measure isinstance

section "state that outlives a call, in tea/ outside tests"
measure ambient

section "lines per module"
measure lines
