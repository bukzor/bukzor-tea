#!/bin/bash
# Builds basedpyright's `pyright-internal` at the tag `./version` pins, in a
# clone at `./basedpyright/` (ignored by git), for `measure/src` to import as
# `#pyright/*` (`measure/package.json`). It compiles `./tsconfig.json`, which
# adds declarations to upstream's build; no upstream file is changed.
#
# BASEDPYRIGHT_CLONE=DIR clones from a local clone holding the tag instead of
# downloading. Once built, `./basedpyright/built` holds the tag and commit;
# `measure/src/program.ts` refuses to run unless they match the pin and the
# clone's HEAD.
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
tag="v$(< "$here/version")"
clone="$here/basedpyright"
upstream="${BASEDPYRIGHT_CLONE:+file://$(realpath "${BASEDPYRIGHT_CLONE:-.}")}"
upstream="${upstream:-https://github.com/DetachHead/basedpyright}"

if (( DEBUG > 0 )); then
  set -x
fi

if [[ ! -d "$clone" ]]; then
  git clone --quiet --depth 1 --branch "$tag" -c advice.detachedHead=false "$upstream" "$clone"
elif [[ "$(git -C "$clone" rev-parse HEAD)" != "$(git -C "$clone" rev-parse --verify --quiet "$tag^{commit}" || :)" ]]; then
  git -C "$clone" fetch --quiet --depth 1 "$upstream" tag "$tag"
  git -C "$clone" checkout --quiet --detach "$tag"
fi
[[ ! -e "$clone/built" ]] || rm "$clone/built"
if ! git -C "$clone" diff --quiet HEAD -- .; then
  echo >&2 "$clone: upstream files changed; the build takes them as tagged"
  exit 1
fi

(cd "$clone" && pnpm install --silent --frozen-lockfile --filter pyright-internal --filter pyright-root)
"$clone/node_modules/.bin/tsc" -p "$here/tsconfig.json"
printf '%s %s\n' "$tag" "$(git -C "$clone" rev-parse HEAD)" > "$clone/built"
