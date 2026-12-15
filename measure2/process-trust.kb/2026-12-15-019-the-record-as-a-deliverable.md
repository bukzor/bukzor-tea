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
