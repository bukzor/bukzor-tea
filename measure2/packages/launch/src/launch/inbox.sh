#!/usr/bin/env bash
# inbox.sh TOP TREE DIR SECONDS -- COMMAND...    (stdin: the patches to plant, maybe none)
#
# What `unit` runs inside the box (`bin/boxed` with BOXED_OVERLAY), around the worker: plant,
# snapshot, run COMMAND for at most SECONDS, snapshot again, and leave in DIR/changes.patch what
# the worker changed in TREE outside DIR. Passed to `bash -c` as a string, so the worker, which
# may change any file it sees, cannot change this while it runs.
#
# 1. The patches on stdin are applied to the layer (`git apply`), before the worker starts and
#    unseen by it: stdin is read to its end here, and COMMAND's is empty.
# 2. The layer as it then is, TREE but DIR, is hashed into a tree object (`snapshot`): in an index
#    and an object directory of this script's own under /tmp, the repository's objects borrowed
#    read-only, so nothing is written to the repository.
# 3. COMMAND runs under `timeout`, which ends its whole process group at SECONDS (then KILL after
#    10 more), so that the step after it still runs; its exit status is this script's.
# 4. The second snapshot, and `git diff --binary` between the two, to DIR/changes.patch if it is
#    not empty. Paths in it are from TOP. Nothing is asked of the worker.
set -uo pipefail
top=$1 tree=$2 dir=$3 seconds=$4
shift 5

keep=/tmp/.unit-keep
mkdir -p "$keep/objects"
snapshot() {
  GIT_INDEX_FILE=$keep/index GIT_OBJECT_DIRECTORY=$keep/objects \
    GIT_ALTERNATE_OBJECT_DIRECTORIES=$top/.git/objects \
    bash -c 'rm -f "$GIT_INDEX_FILE" && git -C "$1" read-tree HEAD &&
      git -C "$1" add -A -- "$2" ":(exclude)$3" && git -C "$1" write-tree' snapshot "$top" "$tree" "$dir"
}
planted=$(cat)
if [[ -n $planted ]]; then
  printf '%s\n' "$planted" | git -C "$top" apply --whitespace=nowarn - >&2 ||
    { echo "unit: a planted patch does not apply" >&2; exit 3; }
fi
unset planted
before=$(snapshot) || { echo "unit: cannot snapshot the tree before the worker" >&2; exit 3; }

timeout -k 10 "$seconds" "$@" </dev/null
status=$?

after=$(snapshot) || { echo "unit: cannot snapshot the tree after the worker" >&2; exit "$status"; }
GIT_OBJECT_DIRECTORY=$keep/objects GIT_ALTERNATE_OBJECT_DIRECTORIES=$top/.git/objects \
  git -C "$top" diff --binary "$before" "$after" >"$keep/changes.patch"
rm -f "$top/$dir/changes.patch"  # only this script's is kept, never one the worker wrote
if [[ -s $keep/changes.patch ]]; then cp "$keep/changes.patch" "$top/$dir/changes.patch"; fi
exit "$status"
