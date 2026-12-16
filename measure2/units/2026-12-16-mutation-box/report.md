# Report: mutation pass on `packages/box` (unit 2026-12-16-mutation-box)

## Step 1: behaviours the claims rest on (written before any mutant)

Sources: `bin/boxed` (its header says what the box shows and why) and
`packages/box/src/box/boxed.py` (its docstrings: transcript store, the
`held` thresholds of 2x and 10x the expected size).

1. **Read-only binds.** `/usr`, the claude binary, the login file
   `.credentials.json`, the Homebrew prefix, the record schemas, the role
   definitions `task-*.md`, `remind.py` and `bounds.yaml` are read-only.
   The tree is read-only (default), or the copy is read-only (BOXED_COPY).
   `/` and home are remounted read-only.
2. **Writable, and only these.** WRITABLE (or its counterpart in the copy);
   `/tmp` (private); `~/.claude` (private tmpfs); the transcript directory
   under BOXED_RUN; with BOXED_OVERLAY, the tree as a memory layer that is
   lost at exit.
3. **Environment cleared (`--clearenv`).** Only HOME, TMPDIR, UV_CACHE_DIR,
   PATH, ANTHROPIC_BASE_URL (only when non-empty) and
   GIT_DISCOVERY_ACROSS_FILESYSTEM (copy and overlay) are set.
4. **Isolation.** `--unshare-all` except the network (`--share-net`);
   `--new-session`; `--die-with-parent`; no controlling terminal; the
   command's parent is `bwrap` itself (`exec`). Nothing else of the host is
   visible: no other file of the repository, no CLAUDE.md above the tree.
5. **Refused before launch** (status 1 unless stated; usage is status 2):
   bad command line (usage, status 2); tree or writable not a directory;
   writable not under the tree (a sibling whose name starts with the tree's
   name must also be refused); tree not in a git repository; no `claude`
   on PATH; a bind path that does not exist; a login that expires within
   max(900 s, BOXED_SECONDS + 60); with BOXED_OVERLAY: BOXED_COPY or
   BOXED_GIT set, or a tree that holds (or is) the repository's `measure/`;
   BOXED_HIDE without BOXED_OVERLAY, or a hidden path outside the tree.
6. **BOXED_COPY.** The copy is bound at the tree's path; the tree is not
   mounted; the writable directory's counterpart in the copy is the one
   writable; a copy where the tree is the repository root gets a mount
   point for the lent git directory.
7. **BOXED_GIT.** Bound read-only at `<toplevel>/.git`; unset, no git
   directory in the box.
8. **BOXED_RUN.** Transcripts at `<store>/<tree name>/<run name>`, where
   names are non-alphanumerics as `-`; bound read-write at
   `~/.claude/projects`; the same run ID shares, other IDs (and other trees)
   do not. Unset: a private directory named for the cwd, lost at exit.
   `boxed.transcripts` names the same host directory as `bin/boxed`.
9. **BOXED_OVERLAY.** The tree is writable over a memory layer; the
   repository's `.git` is lent read-only over its own layer; the root
   `.gitignore` is lent; hooks are disabled and entries outside the tree are
   marked skip-worktree; `TMPDIR=/var/tmp`; uv's Pythons are lent.
10. **BOXED_HIDE.** Each listed path is shown empty (directory: tmpfs; file:
    empty content); a hidden `.git` is not lent at all.
11. **The command.** Runs in the caller's cwd at its real path, with its
    arguments intact, its exit status passed through and stdin inherited.
12. **`boxed.py`.** `transcripts()` and `name()` agree with `bin/boxed`.
    `held()` sums files+directories and bytes of the stores against
    `max(runs,1)` times 6 entries and 4 MiB; `level` is `stop` at >= 10x,
    `warn` at >= 2x, else `ok`; `warn()` prints one line to stderr only when
    the level is not `ok`, and returns what it was given.

Environment facts found before mutating:

- `uv run pytest packages/box -q -p no:cacheprovider` at baseline: **7 failed,
  103 passed, 2 xfailed** with `TMPDIR=/var/tmp` (all 7 in
  `test_boxed_overlay.py`; bwrap: "Can't remount readonly ... home: Invalid
  argument"). With `--basetemp=/tmp/...`: **2 failed** (the tree is read-only
  test: `../outside.txt` is writable; the private-tmp test: `/tmp` is not
  empty). Both sets are environmental (see the last section).
- Because of those baseline failures, `-x` would stop every mutant at a
  baseline failure and look like a kill. The runner therefore runs without
  `-x` and counts a mutant as killed only by a failure **not** in the
  baseline set.

## Step 2: mutants made

Runner: `/tmp/mut/run.py` (outside this unit; not kept). Each mutant was
applied by exact string replacement (it had to match once), the box tests
were run without `-x` (`uv run pytest packages/box -q -p no:cacheprovider
--basetemp=/tmp/bt-mut`), the file was restored with `git checkout --`, and
a mutant counted as **killed** only by a failure absent from the baseline.

**Deviation:** `-x` was dropped (see above). **Deviation:** the runner was
stopped after B48 and before the rest of the list, because the time for this
unit was running out; the sources were restored by `git checkout` and verified
clean. The mutants not run are listed below as "not run".

### bin/boxed: 48 mutants run (B01-B48)

Killed at once (by the named tests; the rest of each list is in
`/tmp/mut/out.txt`, not kept): B01 errexit, B02 `--` required, B03 unshare,
B04 die-with-parent, B05 new-session, B06 network, B07 env leak, B10 login
writable, B11 private /tmp, B12 private ~/.claude, B13/B14 tree/writable
modes, B15/B16/B17/B18 copy and overlay git variables, B19 schemas
writable, B20 non-task roles, B21 transcript store read-only, B22/B23/B24
store naming, B26 cwd mount point, B27 toolchain, B28 bounds.yaml, B29 uv
share, B30/B31 remounts, B33 login guard, B34 base URL when empty, B35
TMPDIR, B36 PATH, B37 refusal status, B39 writable file, B40 sibling prefix,
B41 writable = tree, B44 hide without overlay, B45 hidden .git refused,
B47 hidden git.

Survived (each one line of why, see "Survivors" below): B08 `/usr` writable,
B09 claude binary writable, B25 no `--chdir`, B32 login margin, B38 tree
as a file, B42 tree = `measure/`, B43 overlay with BOXED_GIT, B46 hidden
.git as a path, B48 skip-worktree at the root.

Not run (time): B49 `exec` dropped, B50 `/dev`, B51 `/lib64` link, B52 git
dir writable, B53 `.gitignore`, B54 skip-worktree vs assume-unchanged, B55
overlay layer location, B56 a control (no-op, must survive); and every
boxed.py mutant P01-P16 (the `held`/`warn` thresholds, the store path,
the run-ID name, the `held` walk). **No boxed.py mutant was run.** That is
the largest gap of this pass: `held`, `Held.level`, and `warn()` have no test
at all in `packages/box/tests/`.

### Survivors

- **B08 `/usr` and B09 claude binary made `rw`: equivalent on this host.**
  Both are on read-only host mounts (`findmnt`: `/usr` and the versions file
  are `ro`), so a `--bind` of them stays read-only. A host with a writable `/usr`
  would be killed by the existing `mounts()` tests, which expect them `False`.
  Latent: no test forces the read-only property independent of the host.
- **B25 no `--chdir`: equivalent in practice.** bwrap keeps the process's
  cwd, and `--dir "$cwd"` (B26, killed) makes it exist inside the box.
- **B32 login margin (60 s) ignored: a hole.** Fixed by a test (below).
- **B38 tree root may be a file: a hole.** Fixed by a test.
- **B42 tree equal to the repository's `measure/` not refused: a hole.**
  Fixed by a test. (The overlay refusal of a `measure` tree was tested only
  for a tree that contains `measure/`.)
- **B43 overlay accepts BOXED_GIT: a hole.** Fixed by a test.
- **B46 hidden `.git` handled as a path: a survivor I did not kill.** With
  the mutant, the hidden `.git` becomes an empty tmpfs; `git` still fails with
  "not a git repository", so the observable difference is only that `.git`
  exists empty. A test would need overlay, which fails in this environment
  (below), so it is left.
- **B48 skip-worktree pass at the root: equivalent here.** At the root there
  are no entries outside the tree to mark, so the pass is empty either way.
  The mutant survived its run; the equivalence is my reasoning, not tested.

### Tests added

`packages/box/tests/test_boxed_holes.py` (4 tests, no overlay mount needed,
all before launch):

- the login guard keeps its 60 s margin (`BOXED_SECONDS=900`, login of 930 s
  refused, 1000 s launched) — kills B32;
- a tree root that is a file is "not a directory" — kills B38;
- a tree that is the repository's `measure/` is refused under overlay — kills B42;
- overlay refuses `BOXED_GIT` — kills B43.

Each new test was checked against its mutant by the runner: all four killed.
The full suite with the new file passes, apart from the baseline failures below.

## Final state

- `git status --short bin packages/box/src`: empty (both sources restored).
- `uv run pytest packages/box -q -p no:cacheprovider` (default `TMPDIR=/var/tmp`):
  **7 failed, 107 passed, 2 xfailed**. The 7 failures are the overlay tests, in
  every run before and after my changes.
- `--basetemp=/tmp/bt-final`: **2 failed, 112 passed, 2 xfailed**. The 2
  failures are the baseline ones in `test_boxed_launch.py`.

So the brief's step-4 check ("passes") is **not met**. The failures are
environmental, and I did not change them (they are not in the brief's
kept area).

## Things I think are wrong or fragile (not fixed)

1. **Overlay tests fail under `/var/tmp`.** bwrap: "Can't remount readonly on
   .../home: Invalid argument" (`--remount-ro` of the home tmpfs inside a
   tmp-overlay tree whose tests live under `/var/tmp`). They pass under
   `/tmp`. This is the 7 failures.
2. **Tests whose assumptions break when the tree is under `/tmp`.** The
   private `/tmp` of the box contains the mount-point scaffold of the tree
   (`bt-mut/...`), so `ls /tmp` is not empty, and the tree's parent
   (`../outside.txt`) is writable through that scaffold. The second is a real
   hole in the claim "nothing writable but WRITABLE, /tmp, ~/.claude, the
   store" if a tree is ever under `/tmp`. Realistic trees are not, so I rate it
   low, but no test or code guards it.
3. **`boxed.py` has no test at all** for `held()`, `Held.level`, `warn()`,
   `fields()`, or `line()`, though its docstring makes the 2x/10x thresholds
   the owner's ruling. This is the biggest gap and was not covered in this unit.
4. **`bin/boxed` B25 `--chdir`** looks redundant with bwrap's cwd handling;
   either the line or a comment about why it is kept would help.
