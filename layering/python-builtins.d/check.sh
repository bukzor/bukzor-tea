#!/usr/bin/env bash
# Rerun every probe that python-builtins.md cites, printing what each shows.
# Needs: python3 (3.13), basedpyright, uv. Scratch goes to a temporary directory.
set -euo pipefail
trap 'echo "check.sh: failed at line $LINENO" >&2' ERR
[[ -n "${DEBUG:-}" ]] && set -x

here="$(cd "$(dirname "$0")" && pwd)"
scratch="$(mktemp -d)"
trap 'rm -rf "$scratch"' EXIT

section() { printf '\n== %s\n' "$1"; }
# A probe is expected to print errors and may exit nonzero.
typecheck() { (cd "$1" && basedpyright 2>&1 | grep -v '^+' | sed "s#$PWD/##") || true; }

section "run time, process-wide: a .pth that sets builtins.open = None"
uv venv -q "$scratch/venv" --python 3.13
site="$("$scratch/venv/bin/python" -c 'import sysconfig; print(sysconfig.get_path("purelib"))')"
echo 'import builtins; builtins.open = None' > "$site/mydist.pth"
"$scratch/venv/bin/python" -c 'open("/dev/null")' 2>&1 | tail -1 || true
"$scratch/venv/bin/python" -c 'import shutil; shutil.copyfile("/etc/hostname", "/dev/null")' 2>&1 | tail -1 || true
"$scratch/venv/bin/python" -c 'import io; print("io.open still works:", io.open("/dev/null").name)'

section "run time, per module: an import hook that reduces a layer's __builtins__"
(cd "$here/runtime-hook" && python3 main.py)

section "typing, per config: a filtered typeshed (typeshedPath)"
python3 "$here/filtered-typeshed/filter.py" "$scratch/typeshed"
cp -r "$here/filtered-typeshed/purelayer" "$scratch/purelayer"
echo '{"typeCheckingMode":"strict","typeshedPath":"typeshed","include":["purelayer"]}' > "$scratch/pyrightconfig.json"
typecheck "$scratch"

section "typing, per distribution: a __builtins__.pyi at each source root"
typecheck "$here/per-distribution"

section "typing, nesting: strict inside lax, lax inside strict"
typecheck "$here/nesting"

section "one definition, typing"
typecheck "$here/one-definition"

section "one definition, run time"
(cd "$here/one-definition" && python3 -W ignore main.py)
