#!/usr/bin/env bash
# Rerun the probes of the policy's lowering criteria in Lean and TypeScript.
# Needs: lake (the toolchain each lean-toolchain names), pnpm, and a tsc
# (TSC, default: the one under /measure). Scratch goes to a temporary directory.
set -euo pipefail
trap 'echo "check.sh: failed at line $LINENO" >&2' ERR
[[ -n "${DEBUG:-}" ]] && set -x

here="$(cd "$(dirname "$0")" && pwd)"
tsc="${TSC:-$here/../../measure/node_modules/.bin/tsc}"
scratch="$(mktemp -d)"
trap 'rm -rf "$scratch"' EXIT
cp -r "$here/lean" "$here/ts" "$scratch/"

section() { printf '\n== %s\n' "$1"; }
# A probe is expected to print errors and may exit nonzero.
lean() { (cd "$scratch/lean/$1" && lake build C 2>&1 | grep -E '^error|Build completed') || true; }

section "Lean, plain imports: C names A through B, undeclared, and builds"
lean classic

section "Lean, the module system: B's import of A is private, so C fails"
lean modules

section "Lean, the module system: B re-exports A (public import), so C builds"
lean reexport

section "TypeScript, pnpm: an undeclared package, the platform's library and its globals"
(cd "$scratch/ts" && pnpm install --offline --silent && cd packages/c && "$tsc" -p . 2>&1) || true
