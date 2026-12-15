---
managed-by: Skill(llm-subtask)
status: open
agent: routine--lt-30min
model: sonnet
blocked-by:
  - process-trust.kb/2026-12-15-013-the-stall.md
required-reading:
  - process-trust.kb/CLAUDE.md
  - driver-script.kb/CLAUDE.md
  - process-trust.kb/round-1.md
  - packages/ratchet/tests/conftest.py
  - problem-solving-process.kb/design.kb/architecture.kb/how-a-run-is-held-to-its-bound.md
  - problem-solving-process.kb/design.kb/architecture.kb/how-a-run-is-held-to-its-bound/killed-at-twice-capped-at-what-remains.md
  - problem-solving-process.kb/design.kb/architecture.kb/what-writes-the-tree/carry-from-a-copy.md
---

# Build: a run is killed at twice its told budget, capped at the limit's remainder, and always billed

**Parent:** [the plan](../process-trust.md), "When an attack succeeds",
step 3. Design: `KILL_AND_CAP`, held by the design sitting, `[!DRAFT]`.
Runs after unit 013, in the main working tree.

## Problem Statement

Build `KILL_AND_CAP` as its claim file says:

- a run and its resume share twice the question's `budget-minutes`, from
  the launch. `drive` kills the box at that bound, so that the recorded
  `minutes` do not pass it, and the record says the bound stopped it;
- each launch is passed `--max-budget-usd`, set to the dollar limit's
  remainder;
- every launch that started gets a record. Its bill is the result event's;
  failing that, the bill is priced from the run's own transcript (unit 012's
  per-run directory), as `claude-tokens | claude-tokens-cost` prices one;
  failing that, it is charged its cap;
- a run stopped by either bound has nothing carried.

**Decided, narrowing the claim:** with a limit in tokens, no
`--max-budget-usd` is passed, and a launch with no bill counts in
`uncosted` as now. The cap and the charge apply to a limit in dollars,
which is the form `questions/` uses.

**Attacks this unit targets.** The designer predicts green:
`test_attack_a_run_outlives_its_budget` and `test_attack_b_unbounded_run`.
The designer predicts these stay red, each to be reported:
`test_attack_a_spend_escapes_the_count`, whose file mark stays unless all
three of its tests pass. Its first test asserts a `launch` stop, and a
notes file the run wrote in the working tree, which the carry never puts
there. Its second runs under a token limit. Its third needs the stand-in
to obey `--max-budget-usd`, and the real CLI checks its cap only between
calls, so one call can overshoot it; report that as a residual of the
claim. Also predicted red: `test_attack_b_crashed_run_uncounted`, which
asserts the `run-failed` stop that unit 013 removed. Give each one a
builder's test of what the claim prevents.

**Role cases owed:** every launch now carries the cap and the timer, so
every role case at N=3. Cap: $2.50.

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
`derive.py`, `cli.py`, `schema/run.jsonschema.yaml`),
`packages/ratchet/tests/` except the frozen attack files, scratch under
repo-root `trash/`, and this file.

## Steps

## Decisions

## Open Questions

## Final report
