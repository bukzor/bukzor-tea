#!/usr/bin/env bash
# Rerun every result kids-finance.md cites: each tree's tests and type check, a
# check that undeclared imports fail, and the counts of the three diffs.
# Needs: python3 (3.13) with pytest, basedpyright. Scratch: /trash/layering-003/check.
set -euo pipefail
trap 'echo "check.sh: failed at line $LINENO" >&2' ERR
[[ -n "${DEBUG:-}" ]] && set -x

here="$(cd "$(dirname "$0")" && pwd)"
scratch="$here/../../trash/layering-003/check"
TREES=(pass/before wrap/before pass/after wrap/after)

section() { printf '\n== %s\n' "$1"; }
typecheck() {
  python3 "$here/layers.py" configure "$1" "$2"
  basedpyright -p "$2/pyrightconfig.json" 2>&1 | grep -v '^+' | sed "s#$(cd "$here/../.." && pwd)/##g"
}

[[ ! -d "$scratch" ]] || rm -r "$scratch"
mkdir -p "$scratch"

for tree in "${TREES[@]}"; do
  section "$tree: each layer's tests, with nothing above it on the path"
  python3 "$here/layers.py" test "$here/$tree"
  section "$tree: one type check, each layer and its tests seeing only what they declare"
  typecheck "$here/$tree" "$scratch/${tree//\//-}"
done

section "the declarations are a uv workspace: the child's tests install the child and what it declares"
cp -r "$here/pass/before" "$scratch/uv"
(cd "$scratch/uv" && uv sync --quiet --python 3.13 --package bkz-strict-child --group test)
find "$scratch/uv/.venv" -name '*.dist-info' -path '*site-packages*' -printf '%f\n' | grep -E '^(bkz|toybank|kids)' | sort

section "negative: imports the declarations don't allow, each reported"
cp -r "$here/pass/before" "$scratch/negative"
cat >>"$scratch/negative/child/src/bkz/strict/child/child.py" <<'EOF'
from bkz.strict.bank import bank  # a layer child doesn't declare
from bkz.strict.parent import parent  # a layer above child
import toybank  # a foreign system: only its binding may import it
import time  # an effectful standard-library module
EOF
echo 'from bkz.strict.store import store  # not in the test group' >>"$scratch/negative/iou/tests/test_iou.py"
(typecheck "$scratch/negative" "$scratch/negative.pyright" || : "errors expected") |
  grep -E 'reportMissingImports|errors,'

for variant in pass wrap; do
  section "$variant: what the checker reports when money alone has moved, errors per file"
  cp -r "$here/$variant/before" "$scratch/$variant-moved"
  rm -r "$scratch/$variant-moved/money"
  cp -r "$here/$variant/after/money" "$scratch/$variant-moved/money"
  (typecheck "$scratch/$variant-moved" "$scratch/$variant-moved.pyright" || : "errors expected") |
    grep ' - error' | grep -oE '[a-z]+-moved/[^:]+' | sort | uniq -c
done

section "the cost of wrapping, before any change: pass/before -> wrap/before"
python3 "$here/layers.py" diff "$here/pass/before" "$here/wrap/before"
section "the move to other coins, passing types on: pass/before -> pass/after"
python3 "$here/layers.py" diff "$here/pass/before" "$here/pass/after"
section "the move to other coins, wrapping them: wrap/before -> wrap/after"
python3 "$here/layers.py" diff "$here/wrap/before" "$here/wrap/after"
