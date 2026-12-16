#!/usr/bin/env bash
# overlay-box.sh WRITABLE_DIR -- COMMAND...   (unit 028 probe; not a product)
# measure2/ shown through a memory-backed overlay (writes vanish at exit), with
# WRITABLE_DIR (real host dir under measure2/) bound read-write over it.
set -euo pipefail
here=$(cd "$(dirname "$(readlink -f "${BASH_SOURCE[0]}")")/../.." && pwd)
top=$(git -C "$here" rev-parse --show-toplevel)
w=$(readlink -f "$1"); shift 2
a=(--unshare-all --share-net --die-with-parent --new-session --clearenv
   --ro-bind /usr /usr --symlink usr/bin /bin --symlink usr/lib /lib --symlink usr/lib64 /lib64 --symlink usr/sbin /sbin
   --proc /proc --dev /dev --tmpfs /tmp --tmpfs "$HOME"
   --ro-bind /home/linuxbrew/.linuxbrew /home/linuxbrew/.linuxbrew
   --ro-bind "$HOME/.local/share/uv" "$HOME/.local/share/uv"
   --overlay-src "$here" --tmp-overlay "$here"
   --bind "$w" "$w")
[[ -z ${WITH_GIT:-} ]] || a+=(--ro-bind "$top/.git" "$top/.git")
a+=(--setenv GIT_DISCOVERY_ACROSS_FILESYSTEM 1 --setenv HOME "$HOME" --setenv TMPDIR /tmp --setenv UV_CACHE_DIR /tmp/uv-cache
    --setenv PATH "$here/.venv/bin:/usr/bin:/bin:/home/linuxbrew/.linuxbrew/bin" --chdir "$here")
exec bwrap "${a[@]}" "$@"
