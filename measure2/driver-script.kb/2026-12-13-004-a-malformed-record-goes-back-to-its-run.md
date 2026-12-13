---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - driver-script.kb/CLAUDE.md
  - process-trials.kb/2026-12-13-001-round-1-sonnet.md
  - packages/ratchet/src/ratchet/drive.py
  - .claude/must-read.kb/when/driving-the-questions-tree.md
---

# A malformed record goes back to the run that wrote it

**Parent:** [the plan](../driver-script.md)

## Problem Statement

Round 1 of the process trials stopped on turn 10 with `stop: lint`: an
accept run wrote a `verdict.yaml` whose `tried` entry held `: ` unquoted,
so YAML read a mapping where the schema wants a string. A slip of
quoting cost the whole round and, by the driving procedure, the owner's
attention. The run that wrote the record is the cheapest party to fix
it, and its session still exists.

Change `ratchet drive` so that, when lint after a run reports problems,
it resumes that run's session once (`claude -p --resume SESSION_ID
--output-format json`, same working directory) with the lint problems as
the prompt and the instruction to correct its own records and nothing
else, then lints again. Clean: the turn goes on as if the run had been
clean. Still not clean, or the resume fails: `stop: lint` as now.

Decided for this unit:

- One resume, never two. What the resume was billed is added to the
  run's record (`billed`, `tokens`, `minutes`), so `spend` counts it; the
  record says a resume happened (find the smallest honest way: a field
  in the run schema, counted by a test).
- First settle and report a fact: on turn 10 the stop was `lint`, yet
  the commit "questions: accept
  trials-1-sonnet/q=largest-region-by-order-value/a=totals-by-region"
  exists and `status` shows that answer `holds`. Either drive commits
  before it lints, or lint did not gate the commit. A record that fails
  lint must not be committed and must not count toward a state; fix
  whichever is wrong, with a test.
- The commit subject says `questions:` for any tree. Make it name the
  tree it commits.
- Update the driving procedure
  (`.claude/must-read.kb/when/driving-the-questions-tree.md`) only where
  this changes what a stop means.
- Last, on the tree `trials-1-sonnet/` only: undo that accept run by
  `git revert` of the commit named above (by message; no hand edit), so
  that `uv run ratchet --root trials-1-sonnet lint` is clean and `next`
  offers the accept again. Launch no run there. This is the one
  exception to the protocol's "write nothing on a tree": it is the
  stand-in's repair of a trial tree, recorded here.
- Try the change on a tree of your own under repo-root `trash/`; a real
  resume of a cheap headless run (haiku) is allowed there, at most
  three launches.

**Scope (only these paths):** `packages/ratchet/src/ratchet/drive.py`,
`packages/ratchet/src/ratchet/schema/run.jsonschema.yaml`, other files
under `packages/ratchet/` only as the commit-order fix needs,
`packages/ratchet/tests/`, the driving procedure named above, the one
revert on `trials-1-sonnet/`, and this file.

## Steps

- [x] Settle the turn-10 fact (Final report).
- [x] Tests first (each new assertion seen red, the gates by mutation).
- [x] Implement in `drive.py`, `derive.py`, run schema.
- [x] Procedure; real resume on a trash tree (haiku).
- [x] Revert the turn-10 accept on `trials-1-sonnet/`; checks; commit.

## Decisions

- Both halves were wrong, so both are fixed. `drive` now commits only a
  tree that lints clean; `derive.answer_state` treats a `finding.yaml` or
  `verdict.yaml` that does not parse or obey its schema as absent (a
  malformed verdict leaves the answer `worked`, so `next` offers accept).
  Only schema-level failure counts in derive; other lint rules
  (`verdict-runs`, `givens`) still do not affect state.
- For derive to validate, the schema validators moved from `lint.py` into a
  new `packages/ratchet/src/ratchet/schemas.py` (lint imports derive, so the
  other direction was circular); `cli.py` and `drive.py` import from there.
- A lint stop leaves the run's files, its run record included, uncommitted.
  `spend` still counts that run record, since it reads the disk.
- No resume after a run that already failed (`run-failed`): the turn stops
  either way, and the prompt would be for a run that may have died.
- A resume that ends with no result event, or one `failure()` rejects, is
  `stop: lint` even when the tree is now clean (`resume-failed` in the stop
  line holds its output); its bill, if any, is still added.
- Resume record: optional `resumed: true` in the run schema; the record is
  rewritten in place with summed `billed`/`tokens` and `ended`/`minutes`
  through the resume. The schema now says "never edited after its turn".
- Subject: `TREE: ROLE PATH-IN-TREE`, e.g. `trials-1-sonnet: accept q=.../a=...`,
  `TREE` being the root directory's name (not the path from cwd).

## Open Questions

- One resume can be spent on layered errors. On the trash trial, haiku made
  the turn-10 mistake by itself (unquoted `: ` in `verdict.yaml` and in
  `notes.yaml`). The resume fixed both parse errors, and the schema error
  under one of them showed up only then (`notes.yaml` was a mapping, not a
  list), so the turn stopped on `lint`. Should the prompt tell the run to
  rerun `ratchet lint` itself before it ends? That is one sentence. It
  needs `uv run` from `measure2/`, which the role agents may not have.
- Problems that were in the tree before the run go into the resume prompt
  too. Nothing lints the tree before a launch.

## Final report

Fact (turn 10): `drive` linted *before* committing, but by design lint did
not gate the commit (docstring: "recorded and committed whatever it left").
`status` said `holds` because `derive` read `verdict: accepted` from a
record whatever its schema said. The malformed field was only `tried[2]`.

Results: `uv run pytest packages` 75 passed; `black --check` clean;
`basedpyright` 0 errors. New tests are in `packages/ratchet/tests/test_drive.py`
(resume fixes, resume leaves problems, resume fails, subject names the
tree) and `test_derive.py` (a malformed verdict counts for nothing).
Trial: `trash/004-tree/` at the repo root, its own git repo with a haiku
copy of `task-accept`. One turn, two launches (run, then resume, in the same
session, $0.0145): the resume did rewrite the records, the record got
`resumed: true`, and drive stopped on `lint` without committing.
Procedure: `.claude/must-read.kb/when/driving-the-questions-tree.md`, one
sentence on what `lint` now means. Revert: commit 79da5446 on
`trials-1-sonnet/`. After it, `lint` is clean and `next` offers that accept
first. Spend drops by that run's bill, since its run record went with it.
Deviation: `cli.py`, `lint.py`, `derive.py` and the new `schemas.py` were
touched under "as the commit-order fix needs".
