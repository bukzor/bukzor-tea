#!/usr/bin/env bash
# Rerun every probe that python-strict.md cites, printing what each shows.
# Needs: python3 (3.13), basedpyright. Scratch goes to a temporary directory.
set -euo pipefail
trap 'echo "check.sh: failed at line $LINENO" >&2' ERR
[[ -n "${DEBUG:-}" ]] && set -x

here="$(cd "$(dirname "$0")" && pwd)"
scratch="$(mktemp -d)"
trap 'rm -rf "$scratch"' EXIT

section() { printf '\n== %s\n' "$1"; }
# A probe is expected to print errors and may exit nonzero.
typecheck() { (cd "$here" && basedpyright -p "$1" 2>&1 | grep -v '^+' | sed "s#$here/##") || true; }

section "run time, without the runtime package: every violation runs"
python3 "$here/runtime/main.py"

section "run time, with it: each violation fails, for bkz.strict.* modules only"
python3 "$here/runtime/main.py" --strict

section "typing, one run: declared layers only, and one standard-library module per wrapper"
python3 "$here/configure.py" "$scratch"
grep -E '^(time|os|json):' "$scratch/typeshed/stdlib/VERSIONS"
typecheck "$scratch/pyrightconfig.json"

section "negative: an empty time.pyi in the layer's own root shadows nothing"
typecheck "$here/negative/local-stub.json"

section "negative: on stubPath it shadows for every file, the wrapper too"
typecheck "$here/negative/stub-path.json"
