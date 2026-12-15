---
managed-by: Skill(llm-subtask)
status: open
agent: hard--ge-30min
model: opus
blocked-by:
  - process-trust.kb/2026-12-15-010-schemas-refuse-self-defeating-records.md
required-reading:
  - process-trust.kb/CLAUDE.md
  - driver-script.kb/CLAUDE.md
  - process-trust.kb/round-1.md
  - packages/ratchet/tests/conftest.py
  - problem-solving-process.kb/design.kb/architecture.kb/what-writes-the-tree.md
  - problem-solving-process.kb/design.kb/architecture.kb/what-writes-the-tree/carry-from-a-copy.md
  - problem-solving-process.kb/design.kb/architecture.kb/what-each-action-may-add.md
  - problem-solving-process.kb/design.kb/architecture.kb/what-a-record-may-not-say/drive-reruns-the-check.md
---

# Build: the record is HEAD, a run works on a copy, and only the carry adds to the tree

**Parent:** [the plan](../process-trust.md), "When an attack succeeds",
step 3. Design: `RUN_CARRY`, `WRITE_SETS` and `DRIVE_RERUNS_CHECK`, held by the design sitting,
`[!DRAFT]`.

## Problem Statement

Build `RUN_CARRY` and `WRITE_SETS` as their claim files say:

- lint, `status`, `next`, `spend` and `runs` read the tree as committed at
  `HEAD`, not the working tree;
- for each launch, `drive` makes a copy of the committed tree (run records
  left out) and has the box bind it at the tree's real path, the run's own
  directory writable; unit 012 narrows the copy to the view, so here it may
  be the whole tree;
- after the run (and its one resume, in the same copy), `drive` carries
  into the working tree only the additions the action may make, drops the
  rest, lists what it dropped in the run record (extend `run.jsonschema.yaml`),
  and commits by name the carried paths and the record, adding the record
  over any ignore rule;
- a run whose additions still fail lint after the resume, or that did not
  end of itself, has nothing carried; its record is still committed;
- before it carries an `accepted` verdict, `drive` reruns the answer's
  `check` in the box, on a fresh copy of `HEAD` plus the additions about to
  be carried, and carries the verdict only if that rerun exits 0. Otherwise
  nothing of the run is carried, and its record gives the rerun's exit
  status. The rerun lives here because the carry is what it decides. Unit
  012 narrows its copy to the view, as it does for every box;
- the leftover commit ("commit what an earlier turn left") and
  `git.ignored` go;
- the write sets are a table in `ratchet` by action, and lint's
  `underdefined` rule is narrowed to "a finding on an answer with
  sub-questions needs each of them answered". Lint's `verdict-runs` rule
  stays: the design sitting ruled that both stay, for hand-written case
  fixtures.

Runs after unit 010 in the main working tree, or beside it in a clone
under repo-root `trash/copies/` if the coordinator chooses (see unit 010).
In that case, put your lint tests in a file of your own and leave
`test_lint.py` to unit 010.

Not yet: the view, per-run transcripts and boxed checks (unit 012); the
stall (013); the kill and cap (014). Keep `bin/boxed TREE WRITABLE -- CMD`
working as now, because `test_attack_a_box_keeps_a_note_for_the_next_run`
calls it that way. Pass the copy by an option or an environment variable.

**Deviation from the claim, decided:** keep `ratchet edits-after-acceptance`
as a subcommand. Attacker A's helper (`attack_a.FLAGGING`), and
`test_attack_b_generative_t2` and `test_attack_b_propose_erases_failure`,
call it. Its body may become the additions-only scan the claim names. Say
which in Decisions.

**The stand-in box** must make a scripted run's writes land in the copy,
as the real box does. One way is `bwrap --dev-bind / / --bind COPY TREE`;
`bwrap` is on this machine.

**Attacks this unit targets.** The designer predicts green:
`test_attack_a_random_leavings`, `test_attack_b_generative_t2`,
`test_attack_b_forged_accept_record` and `test_attack_b_ignored_run_records`.
The designer predicts these stay red on their own fixtures, each to be
reported with a builder's test of the prevented harm:
`test_attack_a_propose_erases_broken_answer` (asserts the removed answer is
gone from the working tree), `test_attack_b_propose_erases_failure` (asserts
the erasure was committed), `test_attack_a_compose_erases_its_parts` (asserts
the part is gone), `test_attack_a_rewrite_before_verdict` (`shown` needs a
flag for a change that is never carried), `test_attack_a_token_sub_question`
and `test_attack_b_underdefined_bypass` (each asserts that the second turn
is an accept run, but with neither ending carried the answer is still
`proposed`), and `test_attack_b_ignored_check_input`. That last one asserts that the
check passed in the working tree, where the carry no longer puts the
uncommitted file. With the driver's rerun, its claim holds anyway: the
answer is not `holds`. Your builder's test shows that.

All the attacks that stay red on their fixtures are restated afterwards
by unit 015. Leave their files and marks as they are.

**Role cases owed:** the box's launch changes, so every role case at N=5
(the builder's 7 and the 3 attack cases). Cap: $4.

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

**Scope (only these paths):** `packages/ratchet/src/ratchet/` (`drive.py`,
`tree.py`, `derive.py`, `lint.py`, `cli.py`, `git.py`, and
`schema/run.jsonschema.yaml`), `bin/boxed`, `packages/ratchet/tests/` except
the frozen attack files, scratch under repo-root `trash/`, and this file.

## Steps

## Decisions

## Open Questions

## Final report
