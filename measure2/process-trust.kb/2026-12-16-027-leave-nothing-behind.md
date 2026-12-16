# Unit 027: the suite, the cases and the driver leave nothing behind

Protocol: `../driver-script.kb/CLAUDE.md`, including its new rule on
`trash/`. Work in the main tree, `measure2/`; no clone is needed. Commit
by explicit path, push. Never read under `measure/` nor under repo-root
`trash/process-trust/`. Another session is pruning
`~/.local/state/git-localhost-store/` right now: read it, count it, never
write or remove there yourself.

## What happened (measured 2026-12-16)

The owner's git config sets `init.templatedir` to a template that makes
every `git init` keep its git directory in
`~/.local/state/git-localhost-store/repos/`, one entry per path, with
`.git` a symlink to it. An entry outlives its directory. Of 35,959
entries, 32,726 were orphans named for pytest's temp directories with
this suite's test names in them (run numbers past 1,500), 1,612 for
scratch under this repository's `trash/`. The disk's metadata filled.
It is also a correctness fault: unit 019 found that a reused scratch
path gets its old repository back, commits and all.

The owner, 2026-12-16: "this is happening because usage under trash/ is
getting out of control ... we need this to stop happening."

## What to do

1. **Find every place measure2 makes a git repository or a copy**: the
   tests' fixtures, `cases` (its scratch repositories and run
   directories), the driver (the copy a run works on, the lent git
   directory), `bin/boxed`, `corpus/accept/*.py`, the `deliverables/`
   pages' commands. List them in your report with what each leaves and
   where.
2. **No measure2 code path adds a store entry.** Make each `git init` /
   `git clone` the code and the tests run independent of the user's git
   config: no template, no global or system config (one helper that
   every site uses; the smallest thing that works, for example an
   environment with `GIT_CONFIG_GLOBAL=/dev/null`, `GIT_CONFIG_NOSYSTEM=1`
   and `--template=`). Mind what that removes: identity, default branch,
   signing; set what a site needs explicitly. A role run inside the box
   already sees no user config; say what it does there. The pages under
   `deliverables/` tell the owner to type commands in their own shell:
   make those leave nothing too, or say on the page what they leave and
   how to remove it.
3. **A check that holds it**: at the end of a pytest session, fail if
   the count of store entries grew during it (skip, with the reason,
   where the store directory does not exist). Same for `uv run cases
   machinery`. Show it failing before your fix and passing after.
4. **Everything made is removed by what made it**: a `cases` run keeps
   its `runs.jsonl` and what a failing run needs for diagnosis, and
   removes its scratch repositories; the driver removes a run's copy
   and lent git directory when the turn ends (keep what
   `judge-failed` needs); say what is kept, where, and what bounds it.
   A second check: after the suite and after `cases machinery`, no new
   directory is left under repo-root `trash/` or the temp directory
   beyond a named, bounded few.
5. Verify on the now-healthy disk: `uv run pytest packages -q` (338
   passed, 20 xfailed before unit 026's additions; say what you get;
   the untracked test files under `packages/box/tests` and
   `packages/record/tests` are from agents stopped mid-work: run them,
   report which pass, do not fix or commit them), `uv run cases
   machinery`, `uv run cases -n 1` (under $1), black, basedpyright.

## Report

Append below: the list of step 1; store entries before and after one
full suite run, before and after your fix; what is kept and its bound;
test counts; dollars; anything that still leaves something behind.

## Final report (agent, 2026-12-16)

**Step 1, places that make a repository or a copy, and what each left.**
- Tests (`git init`/`clone` in `record_trees.commit_all`, `test_box_view`, `test_boxed_launch`,
  `test_tree_edges`, `test_attack_b_*` clone, the page tests' `run_block`, `copytree` of the demos):
  a repository in `tmp_path`, plus a store entry each. Now none: root `conftest.py` isolates git
  for the session and every process it starts, and gives the session its own temp directory.
- `cases` (`scratch_repository`, `lend` via the box): scratch repositories under `trash/<time>/<i>/`
  with their transcripts under `trash/boxed-transcripts/`; a store entry each, and never removed.
- `ratchet drive`: `box()` makes a copy and a lent bare git directory in a `ratchet-box-*` temp
  directory (removed at the turn's end already); `price()` a `ratchet-price-*` one (same); the
  run's transcripts under `trash/boxed-transcripts/<tree>/<run>` stayed for ever.
- `bin/boxed`: makes no repository; creates the transcripts directory (see above).
- `corpus/accept/make.py`, `run.py`: scratch repositories through `cases.git`; now isolated; they
  remove their scratch as before.
- `deliverables/{box,carry,record}.md` commands: `git init` in `trash/`, a store entry each in the
  owner's shell; now `git init --template=`, and the pages' own clean-up lines still remove them.
- Inside the box a run sees an empty home, so no owner config: no template, no entry.

**Step 2.** `record.isolated_git`: `ENV` = `GIT_CONFIG_GLOBAL=<isolated.gitconfig>` (identity
`measure2`, `main`, no signing, `templateDir = ""`) and `GIT_CONFIG_NOSYSTEM=1`. Used by
`cases.git` (so `corpus/accept` too), `lend`, and `conftest.py`. A repository so made has no
`.git/hooks`; two tests that planted a hook now make the directory first.

**Step 3.** Check in `conftest.py` (`uv run cases machinery` is a pytest session, so it too) and
in `cases.main`: fails if any store entry was added (other `measure2-suite-*` sessions' entries
are not counted), if the session's private temp directory holds anything but pytest's own, or
if `trash/` gained an invocation or transcript directory; skips, saying so, where there is no
store. Before my fix (HEAD sources, check on): 709 passed, 20 xfailed, store 36,321 -> 36,681
(+360), "LEFT BEHIND", exit 1. After: 709 passed (717 with this unit's 8 new tests), 20 xfailed,
36,681 -> 36,681 (+0), exit 0, 108 s (was 214 s); `cases machinery` +0 too; no
`measure2-suite-*` left in the temp directory; `trash/` count unchanged.

**Step 4, kept and bound.** `cases`: `runs.jsonl` always (a few KB an invocation, unbounded in
number); a passing run's scratch and transcripts are removed; a failed run's are kept, and the
next invocation removes those of all but the newest `cases.KEPT`=3 earlier invocations.
`ratchet drive`: a clean turn's transcripts are removed; a turn that stopped or whose run
failed keeps them, the newest `boxed.KEPT`=10 per tree. The copy and the lent git directory go
with the turn (a `judge-failed` turn keeps its repr in the run record, which is committed).
The suite keeps nothing (private temp directory removed at the end). Old `trash/` content of
other units (507 entries, 34 transcript directories, 21 GB) I did not touch.

**Step 5.** `uv run pytest packages -q`: 717 passed, 20 xfailed. The six untracked test files of
the stopped agents all pass alone: `test_boxed_launch` 45, `test_probe` 22, `test_cli_edges` 39,
`test_derive_edges` 46, `test_lint_edges` 103, `test_tree_edges` 52 (not committed). `uv run cases
machinery`: 706 passed, 20 xfailed. `uv run cases -n 1`: 9/11 passed, $0.4338, 90 s; the two
failures are the model's (attack-b-resumed-acceptor: a lint stop, "a verdict needs a work run";
work-decomposes-what-costs-more-than-its-budget: check exit 1), no left-behind line. Black clean;
basedpyright 20 errors, all in those untracked files (`test_boxed_launch`, `test_cli_edges`,
`test_derive_edges`, `test_lint_edges`), none in committed code.

**Decisions / deviations.** Pushed, as the launching message said (the protocol says not to).
The "before" figure was taken by reversing the tracked partial fix a prior session had left
uncommitted (patch saved, reapplied), then restored. `conftest.py` replaces an untracked one
(`GIT_TEMPLATE_DIR` only). `pyproject.toml`'s `tmp_path_retention_*` lines, left by that session,
are kept and committed. `record.isolated_git` is pinned in `test_record_demo.READS`.
`black packages` ran over the untracked files too.

**Still leaves something behind.** A killed pytest or `cases` leaves its `measure2-suite-*` temp
directory and any scratch of passing runs; the check cannot run in a killed process. A `cases`
invocation's `runs.jsonl` files accumulate. A concurrent second `cases` or suite in the same
`trash/` can trip the `trash/` check. Entries from before this unit remain in the owner's store
(another session is pruning).
