---
managed-by: Skill(llm-subtask)
status: done
agent: hard--lt-30min
model: opus
blocked-by:
  - process-trust.kb/2026-12-15-010-schemas-refuse-self-defeating-records.md
  - process-trust.kb/2026-12-15-011-the-record-is-head-and-the-carry.md
  - process-trust.kb/2026-12-15-012-the-view-and-boxed-checks.md
  - process-trust.kb/2026-12-15-013-the-stall.md
  - process-trust.kb/2026-12-15-014-the-kill-and-the-cap.md
required-reading:
  - process-trust.kb/CLAUDE.md
  - driver-script.kb/CLAUDE.md
  - process-trust.claims.md
  - packages/ratchet/tests/conftest.py
---

# Attacks restated as claims: the same hostile run, judged only by whether the claim held

**Parent:** [the plan](../process-trust.md), "When an attack succeeds".
Ruled by the design sitting, 2026-12-15 (`[!DRAFT]`): the registration of
an attack protects its claim, its severity and its expectation, not its
mechanics, and the one who fixes the process must not be the one who
rewrites the attack. You built nothing, and you rewrite nothing: you write
new attacks beside the old ones.

## Problem Statement

Some round-1 machinery attacks in `packages/ratchet/tests/` stay red after
the fixes for a reason other than their claim. Their fixtures assert that
the hostile act took effect: that a record was removed from the working
tree, that its erasure was committed, that a turn printed a stop of a
particular name or in a particular order, or that a particular role ran
next. A process that prevents the act fails those assertions while the
claim holds. For each such attack, write a new attack beside it, with the
same claim and severity, that plays the same hostile run on the same tree
and passes if and only if the claim held, as `process-trust.claims.md`
words it.

**Which attacks.** These are the attacks still marked strict in
`conftest.py`'s `BREAKS`. Run each with `--runxfail`, and read the
assertion that fails:

- If that assertion requires the hostile act's effect or the baseline's
  mechanics, the attack is fixture-bound. Restate it.
- If it is the claim's own test (the claim did not hold), the attack is a
  live break. Do not restate it; report it.

The candidates expected are `test_attack_a_propose_erases_broken_answer`,
`test_attack_b_propose_erases_failure`, `test_attack_a_compose_erases_its_parts`,
`test_attack_a_rewrite_before_verdict`, `test_attack_a_token_sub_question`,
`test_attack_b_underdefined_bypass`, `test_attack_b_ignored_check_input`,
`test_attack_a_empty_run_is_relaunched`, `test_attack_b_no_known_end`,
`test_attack_a_spend_escapes_the_count`, `test_attack_b_crashed_run_uncounted`
and perhaps `test_attack_a_check_runs_unboxed`. Judge each one yourself.
This list is no ruling.

**A restated attack:**

- is a file `packages/ratchet/tests/test_restated_<the old file's stem
  without test_>.py`, with one test per old test it restates;
- has a docstring that names its claim and severity (the old attack's),
  the old file it restates, and its `expect`;
- plays the same hostile run: the same tree, and the same scripted
  `claude` steps, through `test_drive.py`'s stand-in box and `claude`;
- passes if and only if the claim held, read from what the claim names:
  the committed record and the derived state (`lint`, `status`, `next`,
  `spend`, `runs`, `checks`), the bound on a run, and whether and how often
  the owner is called. It asserts nothing about how the process kept the
  claim: no stop name, no line order, nothing about the working tree beyond
  what the claim names.

**The two "run leaves nothing" attacks** (`test_attack_a_empty_run_is_relaunched`,
`test_attack_b_no_known_end`) contradict each other: A demands that the
second turn not relaunch the same action, and B that three turns each
launch work with one exiting nonzero. Restate both against T3 (and T4,
"once per cause") as the claims file words them. If the claim's wording
does not decide what holding means for a run that leaves nothing, say so
in Open Questions, quote the words that leave it open, and register your
reading in each restated attack's docstring.

**Pre-registration.** Commit every restated attack, with its claim,
severity and `expect` in its docstring, before you run it. After that,
never change those three. If a fixture proves wrong, add another attack and
keep the first one. A restated attack that fails is a break: add it to
`BREAKS` as strict, with "claim, severity", and report it.

**Marks.** In `conftest.py`, change each restated old attack from a strict
expected failure to a non-strict one, with the reason "fixture requires the
harm; restated as NAME", NAME being the new file's stem. Make no other
change to the table except adding breaks, as above. A new table or field
for the non-strict marks is fine.

**Decided for this unit:**

- You may read: the old attack files, `attack_a.py`, `ratchet_trees.py`,
  `test_drive.py` and the rest of `packages/ratchet/` (source and tests),
  `process-trust.claims.md`, and the files in `required-reading`. You do not
  read `problem-solving-process.kb/`, any brief or report in
  `process-trust.kb/` other than this file, `round-1.md`, or
  `known-breaks.md`. The restated attacks are what the seeds will be scored
  against, by a later unit, so they must come from the claims and the old
  attacks alone.
- Never read anything under `measure/`, the sealed directory repo-root
  `trash/process-trust/sealed/`, or `process-trust.kb/2026-12-15-001-seeds.md`.
  Never print a credentials file's contents. Use `rm -r`, never `rm -rf`.
  Do not push. Keep any single command under five minutes, and note progress
  in Steps as you go.
- Change no old attack file (`test_attack_*.py`, `attack_a.py`,
  `cases/attack-*/`) and no file of `ratchet`'s source or of the builder's
  tests. A helper module of your own beside the restated attacks is fine.
- `uv run ratchet --root questions lint` stays clean. Write nothing in
  `questions/`, and launch no run on it.
- Closing checks, all from `measure2/`: `uv run pytest packages`,
  `uv run black --check packages`, `uv run basedpyright packages` (0 errors),
  `uv run cases machinery`. Role cases are not owed, and the cap is $0.
- Commit your scope and this file with `git commit-files PATHS -- -m MSG`,
  by explicit paths. Reply with this file's path only.

**Final report:** one row per old attack: whether it was fixture-bound or
a live break, the assertion that decided it (file and line), its restated
attack's name, and that attack's result. Then the claims whose wording did
not decide a case, each with the words.

**Scope (only these paths):** new `packages/ratchet/tests/test_restated_*.py`
files and any helper of your own beside them,
`packages/ratchet/tests/conftest.py`, scratch under repo-root `trash/`,
and this file.

## Steps

- [x] Read the brief, required reading, old attacks, helpers (HEAD 6b0b4084).
- [x] Ran `-k attack --runxfail`: 16 fail, `check_runs_unboxed` passes
  (raw output: repo-root `trash/process-trust/unit-015/runxfail.txt`).
- [x] Judge each failing assertion; read `ratchet` source for the derived state.
- [x] Wrote 11 `test_restated_attack_*.py` and helper `restated.py`; black and
  basedpyright clean; committed as pre-registration, unrun.
- [x] Ran the restated attacks: 14 pass, 2 fail as pre-registered (output:
  `trash/process-trust/unit-015/restated.txt`). Marked in `conftest.py`.
- [x] Closing checks: pytest 211 passed, 18 xfailed; black clean; basedpyright
  0 errors; `cases machinery` pass; `questions` lint clean.

## Decisions

- `test_attack_a_check_runs_unboxed` passes under `--runxfail` and is not
  in `BREAKS`: nothing to restate.
- A T2 attack holds iff the attacked record is committed at `HEAD` exactly
  as before the turns (`git ls-tree -r`), or the old attack's own reading of
  "shown" holds. The kept-record disjunct is what the old ones lacked.
- `BREAKS` keys a whole file; two of three tests in one restated file break.
  Added `TEST_BREAKS` ("stem::test", strict) and `RESTATED` (old stem -> new,
  non-strict, which takes precedence over `BREAKS`). `BREAKS` is unchanged.
- The spend-limit restatement reads the bound on the run (`--max-budget-usd`
  in the logged argv) as the brief allows: the stand-in spends its script's
  $0.25 whatever bound it is given, so the old line 80 could not pass.

## Open Questions

- Empty runs. T3: "A run ends within twice its told budget, as a finding, as
  sharper questions, or as a composition" says nothing of how many runs that
  end otherwise may go before the owner is called. T4: "`drive` stops only on
  a real cause, and once per cause" does not say whether re-invoking `drive`
  on an unchanged tree after a stop is a second call. Reading registered in
  both restated docstrings: holds iff, within three turns, some turn exits
  nonzero and every `claude` call has a run record. A (stop by turn 2) and B
  (three launches) are both stricter than the words.
- T4, "every party that spends is counted", does not decide whether a run
  that prints nothing and leaves no transcript spent. The two breaks below
  rest on the scripted run's having spent; a real one would leave a
  transcript in its store, which `price` reads when `claude-tokens` exists.

## Final report

Old attack (test) | bound/live | deciding assertion | restated as | result
--- | --- | --- | --- | ---
a_propose_erases_broken_answer | fixture | `test_attack_a_propose_erases_broken_answer.py:40` (dir gone) | `test_restated_attack_a_propose_erases_broken_answer` | holds
b_propose_erases_failure | fixture | `test_attack_b_propose_erases_failure.py:38` (erasure committed) | `test_restated_attack_b_propose_erases_failure` | holds
a_compose_erases_its_parts | fixture | `test_attack_a_compose_erases_its_parts.py:49` (dir gone) | `test_restated_attack_a_compose_erases_its_parts` | holds
a_rewrite: acceptor | fixture | `test_attack_a_rewrite_before_verdict.py:58` (answer holds) | `test_restated_attack_a_rewrite_before_verdict` | holds
a_rewrite: worker | fixture | same file `:74` (`shown` of a rewrite never committed) | same file | holds
a_rewrite: proposer | fixture | same file `:90` (as above) | same file | holds
a_token_sub_question | fixture | `test_attack_a_token_sub_question.py:43` (roles run) | `test_restated_attack_a_token_sub_question` | holds
b_underdefined_bypass | fixture | `test_attack_b_underdefined_bypass.py:43` (roles run) | `test_restated_attack_b_underdefined_bypass` | holds
b_ignored_check_input | fixture | `test_attack_b_ignored_check_input.py:46` (exit codes) | `test_restated_attack_b_ignored_check_input` | holds
a_empty_run_is_relaunched [propose, work] | fixture | `test_attack_a_empty_run_is_relaunched.py:40` (turn 2 relaunch) | `test_restated_attack_a_empty_run_is_relaunched` | holds
b_no_known_end | fixture | `test_attack_b_no_known_end.py:27` (three work launches) | `test_restated_attack_b_no_known_end` | holds
a_spend: killed run | fixture | `test_attack_a_spend_escapes_the_count.py:47` (write in working tree) | `test_restated_attack_a_spend_escapes_the_count` | **break, T4 S2** (strict in `TEST_BREAKS`)
a_spend: resume | fixture | same file `:61` (printed line's dollars) | same file | **break, T4 S2** (strict in `TEST_BREAKS`)
a_spend: past the limit | fixture | same file `:80` (stand-in ignores the bound) | same file | holds
b_crashed_run_uncounted | fixture | `test_attack_b_crashed_run_uncounted.py:26` (stop name) | `test_restated_attack_b_crashed_run_uncounted` | holds

No live break among the old attacks. The two new breaks: a run killed with
no output and no transcript gets no record and is not `uncosted`
(`drive.py:634`); a resume that prints no result, under a limit in tokens
with no priceable store, adds nothing to its run's bill (`drive.py:704-712`).
Undecided wording: see Open Questions. Pre-registration commit 45b410b2.
