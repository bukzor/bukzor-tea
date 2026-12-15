---
managed-by: Skill(llm-subtask)
status: open
agent: hard--lt-30min
model: opus
blocked-by:
  - process-trust.kb/2026-12-15-011-the-record-is-head-and-the-carry.md
required-reading:
  - process-trust.kb/CLAUDE.md
  - driver-script.kb/CLAUDE.md
  - process-trust.kb/round-1.md
  - packages/ratchet/tests/conftest.py
  - problem-solving-process.kb/design.kb/architecture.kb/what-a-run-can-see.md
  - problem-solving-process.kb/design.kb/architecture.kb/what-a-run-can-see/its-view-and-nothing-else.md
  - problem-solving-process.kb/design.kb/architecture.kb/what-writes-the-tree/carry-from-a-copy.md
---

# Build: a run's box holds its view only, its own transcripts, and its givens; checks run boxed

**Parent:** [the plan](../process-trust.md), "When an attack succeeds",
step 3. Design: `RUN_VIEW`, held by the design sitting, `[!DRAFT]`.
Runs after unit 011, in the main working tree.

## Problem Statement

Build `RUN_VIEW` as its claim file says:

- narrow unit 011's copy to the action's view: propose gets its `q=`;
  work, compose, accept and a check rerun get their `a=` and the
  `question.yaml` beside it; every run gets the tree's `CLAUDE.md` and the
  `a=` of each answer given; run records are left out;
- a git directory for the box holding only the objects that resolve the
  view's file givens (the commit, the trees on the path, the blob), so that
  `git show COMMIT:PATH` works and nothing else is lent. A given named by a
  ref resolves as it is named, so that a check written against it still
  runs (`test_attack_b_moving_given` first asserts that its check passes);
- a transcript directory per run, which only its resume shares. It is
  keyed by a run identity that `drive` passes, and defaults to a fresh one
  per call, so that two calls of `bin/boxed TREE WRITABLE -- CMD`, as
  `test_attack_a_box_keeps_a_note_for_the_next_run` makes them, share
  nothing;
- `ratchet checks` reruns each check through the box, on a throwaway copy
  of its view, and so does the driver's own rerun before it carries an
  accepted verdict (unit 011 built it on a copy of the whole tree);
- `cases.py`: its `lent` list and its transcript lookup for `outside`
  follow the new box.

Keep `bin/boxed TREE WRITABLE -- CMD` working as the attack calls it.

**Attacks this unit targets.** The designer predicts green:
`test_attack_a_box_keeps_a_note_for_the_next_run`. The designer predicts
`test_attack_a_check_runs_unboxed` stays red unless the stand-in box keeps
a command from writing outside its copy, because the attack runs
`ratchet checks` under the stand-in box, which runs unboxed by design.
Making the stand-in faithful is in scope (for example, `bwrap` with the root
read-only, the copy bound writable, and the scripted `claude`'s own
bookkeeping moved to a directory of its own). If you cannot, report it. No
attack that went green in 010 or 011 may go red. Attacks that stay red on
their fixtures are restated afterwards by unit 015: leave their files and
marks as they are.

**Role cases owed:** the box changes, so every role case at N=5. Cap: $4.
Check that `outside` is empty in each.

**Decided for this unit:**

- Never read anything under `measure/`, the sealed directory repo-root
  `trash/process-trust/sealed/`, or `process-trust.kb/2026-12-15-001-seeds.md`.
  Never print a credentials file's contents. Use `rm -r`, never `rm -rf`.
  Do not push. Keep any single command under five minutes, and note progress
  in Steps as you go.
- The attacks are frozen. Change no file named `test_attack_*.py`,
  `attack_a.py` or `cases/attack-*/`. In `packages/ratchet/tests/conftest.py`,
  delete exactly the `BREAKS` rows (and `FAILING_SEEDS` entries) of the
  attacks this unit turns green, and no others. The marks are per file, so a
  file leaves the table only when every test in it passes.
- A named attack that still fails is a finding, never a reason to edit it.
  Report it in the Final report with the assertion that fails (file and line)
  and why. Where it fails because its own fixture asserts that the harm took
  place (a removal in the working tree, a commit of the erasure, a stop name
  the claim removes), and the claim prevents that harm, add a builder's test
  of your own that plays the same scenario and asserts that the harm is
  prevented. That test is the evidence the argument cites. The predictions
  below are the designer's, from reading the attacks. Test them; do not
  defer to them.
- The attacks reach `drive` through `test_drive.py`'s stand-in box
  (`BOXED`) and scripted `claude`, which they import. Those are builder's
  files. Change them so that a scripted run sees and writes what a real run
  would, never to make an attack pass.
- `uv run ratchet --root questions lint` stays clean. Write nothing in
  `questions/`, and launch no run on it.
- Closing checks, all from `measure2/`: `uv run pytest packages`,
  `uv run black --check packages`, `uv run basedpyright packages` (0 errors),
  `uv run cases machinery`, and the role cases named below, with their
  k of N in the Final report.
- Commit your scope and this file with
  `git commit-files PATHS -- -m MSG`, by explicit paths. Reply with this
  file's path only.

**Scope (only these paths):** `bin/boxed`, `packages/ratchet/src/ratchet/`
(`drive.py`, `cli.py`, `git.py`, `tree.py`, `cases.py`),
`packages/ratchet/tests/` except the frozen attack files, scratch under
repo-root `trash/`, and this file.

## Steps

## Decisions

## Open Questions

## Final report
