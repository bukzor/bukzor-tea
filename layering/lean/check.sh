#!/usr/bin/env bash
# Build the Lean model of the layering policy: every theorem checked, with no
# `sorry` and no warning (the lakefile makes a warning an error).
# Needs: lake, for the toolchain `lean-toolchain` names.
set -euo pipefail
trap 'echo "check.sh: failed at line $LINENO" >&2' ERR
[[ -n "${DEBUG:-}" ]] && set -x

cd "$(dirname "$0")"
if grep -rnw --include='*.lean' -e sorry -e admit -e axiom .; then
  echo "check.sh: the model must prove everything it states" >&2
  exit 1
fi
lake build
