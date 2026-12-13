---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - driver-script.kb/CLAUDE.md
  - process-trials.kb/2026-12-13-004-round-2-haiku.md
  - driver-script.kb/2026-12-13-004-a-malformed-record-goes-back-to-its-run.md
  - driver-script.kb/2026-12-13-005-why-runs-write-malformed-records.md
  - packages/ratchet/src/ratchet/drive.py
  - packages/ratchet/src/ratchet/lint.py
---

# Lint judges what git would keep

**Parent:** [the plan](../driver-script.md)

## Problem Statement

Round 2 of the process trials stopped on turn 8 with `stop: lint`, on
`trials-2-haiku/q=invoice-total-in-euros/a=nine-of-twelve/__pycache__`:
a directory Python left when an earlier run imported a module, which
`.gitignore` already ignores. The propose run of turn 8, which had
nothing to do with it, was resumed to fix it (billed, `resumed: true`)
and could not; its records sit uncommitted in the working tree. Three
things, in order:

1. **Lint skips what git ignores.** The tree's shape is what would be
   committed; a path `git check-ignore` matches is not part of it. With
   a test. Lint still rejects an untracked, unignored stray.
2. **A run is resumed only for problems under its own directory.** A
   lint problem elsewhere is `stop: lint` without a resume, and the stop
   line says which problems were the run's and which were not. The lint
   problems sent to a resumed run are kept in its run record, so a
   later reader can learn what was malformed (unit 005's open
   question). With tests.
3. **Settle what a `lint` stop leaves behind**, and make it sound: after
   such a stop, the run's records are on disk and uncommitted. Say what
   the next `drive` turn does with them today (does `next` count them;
   are they ever committed), and make the smallest change so that no
   record a state rests on stays uncommitted once lint is clean again:
   the next turn commits what earlier turns left, or refuses to go on
   and says so. With a test. Decide which, and say why in Decisions.

Then two edits of text:

4. In `questions/CLAUDE.md`, replace the guidance on prose in YAML that
   the commit "questions/CLAUDE.md: ..." about quoting added (find it by
   the example verdict) with one unconditional rule, per the owner
   ([!@bukzor] 2026-12-13: "all freeform strings use block notation,
   the trailing |"; "i'd never recommend >-. and i'd not encourage
   conditional behavior"): every prose value in a record is a `|`
   block, list items included; with the example verdict rewritten that
   way (no `>-`, no double-quoted prose, no "if it holds a colon").
   Check the example validates. Carry it to `trials/CLAUDE.md` and, if
   it exists by then, `trials-set-2/CLAUDE.md` (another unit is building
   that tree: touch only that one file there, and only if it differs
   from `trials/CLAUDE.md` by its title alone).
5. On `trials-2-haiku/` only, as the stand-in's repair: remove the one
   `__pycache__` directory if step 1 has not already made lint clean,
   and leave the uncommitted propose records exactly as they are for the
   next `drive` turn to meet. Launch no run there. Report what
   `uv run ratchet --root trials-2-haiku lint` and `next` print.

Try changes on a tree of your own under repo-root `trash/`.

**Scope (only these paths):** `packages/ratchet/`, the driving
procedure `.claude/must-read.kb/when/driving-the-questions-tree.md`
where a stop's meaning changes, `questions/CLAUDE.md`,
`trials/CLAUDE.md`, `trials-set-2/CLAUDE.md` as bounded above, the one
directory removal in step 5, and this file.

## Steps

- [x] 1. Ignored paths are not in the tree (tests first).
- [x] 2. Resume only for the run's own problems; record what was sent.
- [x] 3. Leftovers: lint before launch, commit what earlier turns left.
- [x] 4. `|` blocks in `questions/CLAUDE.md`, `trials/CLAUDE.md`.
- [x] 5. `trials-2-haiku/`: lint and next; checks; commit.

## Decisions

- Ignored paths leave the tree at `tree.load` (one `git ls-files --others
  --ignored --directory` per load), not in lint alone: `derive` reads the
  same tree, so an ignored record cannot move a state either. A root git
  itself ignores (a tree under `trash/` inside this repo) is read whole.
- "The run's own" = a problem whose path is the run's directory or beneath
  it. The stop line's `problems` became `own` and `elsewhere`. Sent problems
  go in a new optional run-record field `resumed-for` (old records with
  only `resumed: true` still validate).
- Step 3, today (seen red in a test): `next` and `spend` count the leftover
  records, since they read the disk; the next run commits only its own
  directory, so a leftover under it rides in a commit misnamed for that run,
  and one outside it (the propose's `run.propose.1.yaml`) stays uncommitted
  for good. Chosen: commit, not refuse. Each turn now lints first and stops
  before launching on any problem; on a clean tree it commits whatever is
  uncommitted under the root (`TREE: commit what an earlier turn left`).
  Why: the state already rests on those files; refusing would change no
  state, only stall for an owner act the procedure forbids the driver. The
  pre-launch lint also closes unit 004's "nothing lints before a launch",
  so no run is billed on a tree already broken.

## Open Questions

- The leftover commit takes anything uncommitted under the root, not just
  run-written records: a hand edit in a trial tree would ride along, under
  lint's guard only.
- Pre-launch lint means a lint-dirty committed tree (rule change, hand
  commit) now stops every turn until repaired, where before it launched.

## Final report

Checks: `uv run pytest packages` 79 passed; `black --check` clean;
`basedpyright` 0 errors. Tests: `test_lint.py::test_what_git_ignores_is_not_in_the_tree`;
in `test_drive.py`, outside-the-directory (no resume), fails-lint-before-launch,
leftovers-committed-before-launch, and `resumed-for` in the resume test.
Code: `packages/ratchet/src/ratchet/{tree,git,lint,drive}.py`,
`schema/run.jsonschema.yaml`. Procedure: one paragraph in
`.claude/must-read.kb/when/driving-the-questions-tree.md`. Trial:
`trash/006-tree/` (own repo; givens cannot resolve there, so it showed the
`__pycache__` gone from lint and the pre-launch `lint` stop, no launch).
Text: `questions/CLAUDE.md`, `trials/CLAUDE.md`; example validated
(`trash/006-example/verdict.yaml`). `trials-set-2/` did not exist.

`trials-2-haiku/`: step 1 made lint clean, so `__pycache__` stays; propose
records left untouched, still uncommitted. `ratchet --root trials-2-haiku
lint`: no output, exit 0. `next`:

```
{"action": "work", "role": "work", "path": "trials-2-haiku/q=largest-region-by-order-value/a=sum-qty-times-price-by-region"}
{"action": "propose", "role": "propose", "path": "trials-2-haiku/q=litres-delivered-in-log"}
{"action": "propose", "role": "propose", "path": "trials-2-haiku/q=products-below-reorder-level"}
```

The next `drive` there first commits the two leftover propose paths, then
launches that work run.
