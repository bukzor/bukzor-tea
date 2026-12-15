# Unit 019: the record, as a deliverable the owner can try

Protocol: `../driver-script.kb/CLAUDE.md`. Work in the main tree,
`measure2/`. Other agents are working here at once: add files, change
only what this brief names, commit by explicit path, push.

## Why

The owner, 2026-12-15: "i'd like to see a cut of 'deliverables' such that
you can deliver and i can "kick the tires on" parts of the system while
the rest is in flux". The record is the second deliverable: the tree of
`q=SLUG/` and `a=SLUG/` directories, its schemas
(`packages/ratchet/src/ratchet/schema/`), and the commands that only read
it: `uv run ratchet --root DIR status`, `next`, `lint`. It needs no
model, no box and no driver. You are in charge of it as a deliverable.

## What to make

1. `deliverables/record/demo/`, a small tree made for the purpose (an
   invented question; nothing from `questions/`): one question with two
   answers, one accepted and one with sub-questions still open, so that
   `status` and `next` have something to say. It passes `lint`.
2. `deliverables/record.md`, the try-it page. A reader with no context
   can, in ten minutes: read the demo tree and see what each file means;
   run `status`, `next`, `lint` on it; then break it in six or so named
   ways (each one command or one edit on a scratch copy, never on the
   demo itself) and see what the commands say. Pick breaks that show what
   a record may not say: a verdict `accepted` with a failed check, a
   given with no commit, a finding and sub-questions together, a missing
   required field, a name nobody may add, and so on. Include at least one
   break you expect lint NOT to catch, if you find one, and say so
   plainly. Every command on the page is one you ran, with its real
   output, trimmed.
3. A test, `packages/ratchet/tests/test_record_demo.py`: the demo lints
   clean, and each break on the page gives the output the page shows.
4. A check that the record stands alone: `tree.py`, `derive.py`,
   `lint.py`, `schemas.py` import nothing from `drive.py`, `cases.py` or
   `git.py`. If they do, do not change them: list each import in your
   report with what it is used for. Add a test that pins the imports as
   they are now, so a new one shows.

## Bounds

- No model calls; $0.
- Do not read under `measure/`.
- Do not change any existing source or test file.
- `uv run pytest packages` passes before you commit, with the same
  counts as before plus yours.

## Report

Append below: the breaks and what caught each; anything lint misses;
the import list; what the owner should try first; what in the record's
format you found hard to get right by hand (that is evidence about its
ergonomics).

## Final report

[!DRAFT] agent-authored 2026-12-15, unit 019, vetoable.

Made: `deliverables/record/demo/` (question `is-221-prime`; answer
`prime-by-trial-division` accepted but refuted, so state `fails` and the
question stays `open`; answer `composite-by-a-named-divisor` `decomposed`
with open sub-question `does-13-divide-221`, so `next` says `propose` there);
`deliverables/record.md`; `packages/ratchet/tests/test_record_demo.py`.
The test runs the page: each `console` block is rerun in a scratch repo and
its output compared to the page's. 27 tests; `uv run pytest packages` gave
282 passed, 20 xfailed (223 / 18 before, and other sessions added tests
meanwhile). black clean; basedpyright 0 errors.

Decision: the demo's accepted answer is a refutation, not a support. An
answered question stops `ready()` descending (`derive.ready` returns before
visiting children), so with a holding answer `next` is empty everywhere
beneath; the brief wanted `next` to have something to say.

Breaks and what caught each (all by `lint`, rule in parentheses):
1 accepted with `check-exit: 1` (record; also `status` drops the answer to
`worked`); 2 a given with no commit (record); 3 file given at a commit the
repo lacks (givens); 4 given at `HEAD` (record and givens); 5 finding beside
an open sub-question (underdefined); 6 missing `givens` (record); 7 a work
run in a `q=` dir (record); 8 an extra key (record); 9 one agent in work and
accept (verdict-runs); 10 `a=` inside `a=` (shape).

Lint misses (page section 3): an accepted verdict whose `check` exits 1
(`lint` never runs checks; the `check` itself or `ratchet checks`, boxed,
shows it); a hand-typed `need.yaml` (schema-valid, nobody's say; only the
driver's carry keeps roles from writing one); an uncommitted edit (every
command reads HEAD); a record rewritten after the fact (lint clean;
`edits-after-acceptance` catches it, reading git history). Also unshown:
a forged ruling given, `by: owner`, is unverifiable.

Imports (sibling modules, pinned in the test): `schemas` none; `derive` ->
`tree`, `schemas`; `lint` -> `derive`, `schemas`, `tree`, `git`; `tree` ->
`git`. So two imports of `git.py` break "imports nothing from `git.py`":
`tree.py` `from . import git` for `git.committed_files` (read the tree as
committed at HEAD: `git ls-tree`, `git cat-file`), and `lint.py`
`from . import git` for `git.object_exists` (resolve a `{path, commit}`
given). `git.py` itself imports no sibling. None reaches `drive.py`,
`cases.py` or `cli.py`; a test pins the closure. I changed no source.

Try first: section 1 of the page (`status`, `next`), then break 1 and
break 15 (the only one lint passes and another read-only command catches).

Hard to get by hand (ergonomics): (a) an all-digit commit such as
`0000000` is read by YAML as the integer 0 and fails the schema as "not valid
under any given schema", with no hint why; (b) the `oneOf` given errors name
no shape, so a given missing its commit reports only that it matches none;
(c) the record is read from HEAD, so every hand edit must be committed
before any command sees it, which surprised me first; (d) a verdict, a run
record per role and per agent and a `check` with its mode bit make a minimal
accepted answer 7 files, and the executable bit is only a git mode; (e) a
sub-question beneath an open-by-default question cannot be worked once a
sibling answer holds, silently (`next` is empty, `lint` clean).
