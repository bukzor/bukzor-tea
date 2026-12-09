#!/usr/bin/env bash
# Rerun every result kids-finance.md cites: each tree's tests and type check, a
# check that undeclared imports fail, and, per change event, the checker's report
# once money alone has changed and the counts of the diffs, and what the layers
# do at run time with an amount in another currency.
# Needs: python3 (3.13) with pytest, basedpyright. Scratch: /trash/layering-003/check.
set -euo pipefail
trap 'echo "check.sh: failed at line $LINENO" >&2' ERR
[[ -n "${DEBUG:-}" ]] && set -x

here="$(cd "$(dirname "$0")" && pwd)"
scratch="$here/../../trash/layering-003/check"
VARIANTS=(pass wrap)
EVENTS=(japan two-currencies)

section() { printf '\n== %s\n' "$1"; }
typecheck() {
  python3 "$here/layers.py" configure "$1" "$2"
  basedpyright -p "$2/pyrightconfig.json" 2>&1 | grep -v '^+' | sed "s#$(cd "$here/../.." && pwd)/##g"
}

[[ ! -d "$scratch" ]] || rm -r "$scratch"
mkdir -p "$scratch"

for tree in "${VARIANTS[@]/%//before}" "${EVENTS[@]/#/pass/}" "${EVENTS[@]/#/wrap/}"; do
  section "$tree: each layer's tests, with none of its dependents on the path"
  python3 "$here/layers.py" test "$here/$tree"
  section "$tree: one type check, each layer seeing only what it declares, and its tests that and their group"
  typecheck "$here/$tree" "$scratch/${tree//\//-}"
done

section "the declarations are a uv workspace: the child's tests install the child and what it declares"
cp -r "$here/pass/before" "$scratch/uv"
(cd "$scratch/uv" && uv sync --quiet --python 3.13 --package bkz-strict-child --group tests)
find "$scratch/uv/.venv" -name '*.dist-info' -path '*site-packages*' -printf '%f\n' | grep -E '^(bkz|toybank|kids)' | sort

section "negative: imports the declarations don't allow, each reported"
cp -r "$here/pass/before" "$scratch/negative"
cat >>"$scratch/negative/child/src/bkz/strict/child/child.py" <<'EOF'
from bkz.strict.bank import bank  # a layer child doesn't declare
from bkz.strict.parent import parent  # a layer above child
import toybank  # a foreign system: only its binding may import it
import time  # an effectful standard-library module
EOF
echo 'from bkz.strict.store import store  # not declared by iou or its tests group' >>"$scratch/negative/iou/tests/test_iou.py"
(typecheck "$scratch/negative" "$scratch/negative.pyright" || : "errors expected") |
  grep -E 'reportMissingImports|errors,'

section "the cost of wrapping, before any change: pass/before -> wrap/before"
python3 "$here/layers.py" diff "$here/pass/before" "$here/wrap/before"

for event in "${EVENTS[@]}"; do
  for variant in "${VARIANTS[@]}"; do
    moved="$scratch/$variant-$event-money-only"
    section "$event, $variant: what the checker reports when money alone has changed, errors per file"
    cp -r "$here/$variant/before" "$moved"
    rm -r "$moved/money"
    cp -r "$here/$variant/$event/money" "$moved/money"
    (typecheck "$moved" "$moved.pyright" || : "errors expected") |
      grep ' - error' | grep -oE -- '-money-only/[^:]+' | sed 's#^-money-only/##' | sort | uniq -c
    section "$event, $variant: the repair, $variant/before -> $variant/$event"
    python3 "$here/layers.py" diff "$here/$variant/before" "$here/$variant/$event"
  done
done

for variant in "${VARIANTS[@]}"; do
  section "two-currencies, $variant: yen where dollars are expected, at run time, the child as it stood before"
  python3 -P "$here/across-currencies.py" "$here/$variant/two-currencies" "$here/$variant/before"
  section "two-currencies, $variant: the same, the child repaired"
  python3 -P "$here/across-currencies.py" "$here/$variant/two-currencies"
done
