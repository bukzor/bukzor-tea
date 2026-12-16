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
