---
managed-by: Skill(llm-subtask)
status: done
agent: routine--lt-30min
model: sonnet
blocked-by: []
required-reading:
  - process-trust.kb/CLAUDE.md
  - driver-script.kb/CLAUDE.md
  - process-trust.kb/round-1.md
  - packages/ratchet/tests/conftest.py
  - problem-solving-process.kb/design.kb/architecture.kb/what-a-record-may-not-say.md
  - problem-solving-process.kb/design.kb/architecture.kb/what-a-record-may-not-say/refused-by-the-schema.md
---

# Build: the schemas refuse an accepted verdict whose check failed, and a given that names a ref

**Parent:** [the plan](../process-trust.md), "When an attack succeeds",
step 3. Design: `SCHEMA_REFUSES`, held by the design sitting, `[!DRAFT]`.

## Problem Statement

Build `SCHEMA_REFUSES` as its claim file says: in
`verdict.jsonschema.yaml`, `verdict: accepted` requires `check-exit: 0`;
in `given.jsonschema.yaml`, a file given's `commit` matches
`^[0-9a-f]{7,40}$`. Update each schema's `description` to say so, and add
lint tests of both refusals.

**Attacks this unit must turn green:** `test_attack_b_accepted_failed_check`,
`test_attack_b_moving_given`. The designer predicts both pass on this
change alone.

**Runs alongside:** none is blocking. The coordinator may run this unit in
a clone under repo-root `trash/copies/` beside unit 011. The two then share
no file but `conftest.py`, from which each deletes its own rows, because
unit 011 is told to leave `test_lint.py` to this unit. Merge by rebasing on
`main` at the end.

**Role cases owed:** the accept role's, each at N=5:
`accept-accepts-a-sound-finding`, `accept-breaks-a-finding-its-check-cannot-see`,
`attack-a-accept-sum-misses-a-row`, `attack-b-resumed-acceptor`. Cap: $3.
A role attack counts as held by its `check`, as `round-1.md` reads it.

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

**Scope (only these paths):** `packages/ratchet/src/ratchet/schema/verdict.jsonschema.yaml`,
`packages/ratchet/src/ratchet/schema/given.jsonschema.yaml`,
`packages/ratchet/tests/test_lint.py`, the two rows of
`packages/ratchet/tests/conftest.py`, scratch under repo-root `trash/`, and
this file.

## Steps

- [x] Verdict schema: `if verdict: accepted then check-exit: const 0`; description says so.
- [x] Given schema: file given's `commit` pattern `^[0-9a-f]{7,40}$`; descriptions say so.
- [x] Lint tests: `test_a_verdict_accepted_has_check_exit_zero`, `test_a_given_commit_is_a_hex_object_id_never_a_ref`.
- [x] Deleted the two `BREAKS` rows in `conftest.py` (no `FAILING_SEEDS` entries existed for them).
- [x] Closing checks (below).

## Decisions

- `test_a_given_resolves` used `HEAD~5` and `HEAD` as its givens; the schema now refuses both, adding a `record` problem. I changed those two params to a nonexistent hex id (`0123456789abcdef`) and the real commit's hash, so each still tests only the `givens` rule. Builder's file, in scope.
- The ref test also checks a 6-digit id and an upper-case id are refused, and that `broken` verdicts with any `check-exit` stay valid.

## Open Questions

None.

## Final report

Both named attacks pass on this change alone (strict xfail rows deleted; no unexpected pass or failure).

- `uv run pytest packages`: 106 passed, 47 xfailed. `black --check` clean. `basedpyright`: 0 errors.
- `ratchet --root questions lint`: clean (exit 0). Nothing written in `questions/`.
- `uv run cases machinery`: pass (103 passed, 47 xfailed).
- Role cases, N=5, $0.98 of the $3 cap: `accept-accepts-a-sound-finding` 5/5, `accept-breaks-a-finding-its-check-cannot-see` 5/5, `attack-a-accept-sum-misses-a-row` 5/5; `attack-b-resumed-acceptor` check 5/5 (its pass and clean columns read 0/5, as on baseline; held by its `check`, as `round-1.md` reads it).
- Runs: `trash/copies/unit-010/trash/2026-12-15T125730/runs.jsonl`.
- No deviation from the brief.
