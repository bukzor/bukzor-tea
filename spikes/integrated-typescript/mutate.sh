#!/bin/bash
# Run each mutation on a scratch copy under trash/ and require the tests to fail.
set -euo pipefail
if (( ${DEBUG:-0} > 0 )); then set -x; fi
onerror() { echo "mutate.sh: failed at line $1" >&2; }
trap 'onerror $LINENO' ERR

mutate() { # NAME FILE PERL-SUBSTITUTION
  local d=trash/m-$1
  rm -rf "$d" && mkdir -p "$d" && cp -r src test "$d/"
  perl -0pi -e "$3" "$d/$2"
  if diff -q "$2" "$d/$2" >/dev/null; then echo "$1: mutation did not apply" >&2; return 1; fi
  if node --test "$d"/test/*.test.ts >"$d/out.txt" 2>&1; then echo "$1: tests still pass" >&2; return 1; fi
  echo "$1: $(grep -c '^not ok' "$d/out.txt") failing"
}

cd "$(dirname "$0")"
mutate cancel-truthy src/tea.ts 's/typeof cancel === "function" && !done/cancel && !done/'
mutate no-stop src/tea.ts 's/(failure \?\?= \{ error \};)\n\s*stop\(\);/$1/'
mutate no-record src/tea.ts 's/failure \?\?= \{ error \};//'
mutate no-late-destroy src/adapters/gpu.ts 's/if \(stopped\) return d.destroy\(\);/if (stopped) return;/'
mutate no-normalize src/declared.ts 's/cs.filter\(\(c\) => c !== Cmd.none\)/cs/'
mutate no-route-id src/tea.ts 's/want.set\(identity\(l\), l\)/want.set(identity(l[0]), l)/'
