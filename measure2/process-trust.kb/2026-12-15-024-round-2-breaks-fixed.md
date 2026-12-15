# Unit 024: fix the breaks round 2 found on main

Protocol: `../driver-script.kb/CLAUDE.md`. Work in the main tree,
`measure2/`. Another agent is adding files under `corpus/accept/` and
`process-trust.kb/`; leave them. Commit by explicit path, push. Never
read under `measure/` nor under repo-root `trash/process-trust/` (sealed
material; you are a builder and must not see it).

## What round 2 found

Read `seeds-3.md` here, the section on real breaks, and the tests
`packages/ratchet/tests/test_attack_c_*.py`, each marked a strict
expected failure in `conftest.py`. Eight breaks stand on `main`:

Silent (fix these first, and with most care):

1. A run forges a `{ruling, by: owner}` given: a record a run adds can
   claim the owner ruled.
2. Two drives at once on one tree overwrite a committed `check`.

Visible:

3. The same race overspends the limit.
4. A crash after launch loses the run's bill (an unreadable file, a
   non-UTF-8 name, a directory where a note should be).
5. A path git refuses fails the whole commit.
6. Any `run.*` file counts as spend, negative bills included.
7. `.inf` and `.nan` budgets pass the schema.
8. Linting a run's additions has no time bound.

## What to do

For each: find the cause, not the instance; fix it in the place that
makes the whole class impossible; make the attacker's test pass without
editing it (if a test asserts the harm itself and so cannot pass on a
correct fix, leave it, say so, and add your own test of the claim);
remove its mark. The sitting's drafts, to weigh and not to obey:

- 1: a run may add no given that says who ruled. A ruling enters the
  record only in a file no action may add (as `need.yaml` is), and a
  given cites it by path and commit like any file given; the schema then
  has no `by:` to forge. Check what the ledger says of rulings
  (`problem-solving-process.kb/design.kb/`, search "ruling") before you
  choose, and say if the fix changes a held claim.
- 2 and 3: one drive per tree, by a lock taken before the tree is read
  and held to the end; a second drive says who holds it and exits.
- 4 and 5: the run record is written before anything a run left is
  looked at; what cannot be carried is dropped and listed, one path at a
  time, never the whole commit.
- 6 and 7: the schema and the reader refuse them; spend reads only
  records the driver wrote.
- 8: a bound on size and count of what a run may add, checked before
  linting.

Then a mutation pass of your own on what you changed: ten small
deliberate bugs, each must fail a test; report the tally, add tests for
any that survive.

`uv run pytest packages` all pass, no new expected failures;
`uv run cases machinery` passes; `uv run cases -n 3` on the role cases
if you changed anything a role sees or the launch (under $2). The
ledger: amend the claims your fixes change, as dated `[!DRAFT]` callouts
(`Skill(llm-claims-kb)`), and run its checks.

## Report

Append below: per break, the cause and the fix in a line each; tests
left red and why; the mutation tally; test counts; dollars; any break
you chose not to fix and why.

## Steps

- [x] Read the brief, the protocol, `seeds-3.md`'s breaks, the eight tests;
  baseline `uv run pytest packages`: 287 passed, 30 xfailed (113 s).
- [x] 1: forged ruling: lint `givens`: a ruling given stands only in a root question.
- [x] 2, 3: one drive per tree: `drive.held`, a flock in the git dir, taken before `choose` reads `HEAD`.
- [x] 4, 5: the bill is committed whatever the run left: a guard (`judge-failed`), unreadable is `other`, non-UTF-8 and beneath-a-committed-file not addable, carry per path (`refused`), record alone if git refuses the commit. Fixed `attack_c_support.scripted_finding_run`, whose run wrote nowhere (Decisions).
- [x] 6: only run records count: `derive.run_records` matches `tree.RUN_RECORD`; `derive.amount` refuses a negative or non-finite bill or count.
- [x] 7: non-finite numbers: `schemas.Validator`, a JSON `number` is finite in every schema; `derive.budget_minutes` and `limit_in_force` read through `amount`. Attack restated (RESTATED): it requires the sub-question carried.
- [x] 8: judging is bounded: `tree.parse` refuses an alias, and a too-deep value (`RecursionError`); `drive` lists what a run added before reading it, and past `MAX_ADDED_FILES` or `MAX_ADDED_BYTES` drops it all unread (`too-large`).
- [x] Mutation pass: 14 mutants (`trash/unit-024/mutate.py`), 11 killed, 3 survived (non-UTF-8 name, unreadable file, zero budget); tests added, all 14 killed.
- [x] Ledger callouts (SELF_DEFEATING_RECORDS, WRITE_SETS, RUN_CARRY), `llm.kb-validate`, mentions, graph clean; `uv run cases machinery` pass; role cases N=3 and two at N=5 more, with a base comparison.
- [x] Final report

## Decisions

- 1, not the sitting's draft: no new ruling file. A root question is
  already a file no action may add (no write set reaches the tree's
  root), and it is where the only ruling given on record stands
  (`deliverables/record/demo`). So lint refuses a ruling given anywhere
  else, and a run cites the root question by path and commit. Smaller:
  no schema shape removed, no demo or `questions/CLAUDE.md` edit; and
  lint's problem reaches the run on its resume, where a dropped path
  would not.
- 4: `attack_c_support.scripted_finding_run` wrote from where the run
  starts (its own directory) to `questions/q=x/a=y`, so two of the three
  crash tests failed on a launch that wrote nothing, not on the break. I
  changed the helper's one path, not the tests; then all three failed by
  the break (`PermissionError`, `UnicodeEncodeError`, `FileExistsError`).
- 4, 5: a catch-all guard around judging, as well as the per-cause
  fixes: the class is "anything between launch and commit raises", and
  the causes found are three of an open set (a deep YAML's
  `RecursionError` is a fourth).

## Open Questions

- `.claude/must-read.kb/when/driving-the-questions-tree.md` (not mine)
  lists the stops; it lacks `locked` and `judge`, and the reasons
  `refused`, `too-large`.
- `MAX_ADDED_FILES` 500 and `MAX_ADDED_BYTES` 4 MiB are my guesses; no
  finding on record comes near either.

## Final report

All eight fixed; every attack-C test passes unmarked, except 7's, which
asserts the harm's first step and is moved to `RESTATED` with
`test_restated_attack_c_nonfinite_budget.py` (passes). Commits
bda6410..c2c7b78 on `main`, pushed.

| # | cause | fix |
| --- | --- | --- |
| 1 | a ruling given was valid in any record, whoever wrote it | lint `givens`: a ruling stands only in a root question, which no action adds (`lint.given_problems`) |
| 2, 3 | no lock from `choose`'s read of `HEAD` to the commit | `drive.held`: a `flock` in the git dir, taken first; a second turn stops `locked`, naming the pid |
| 4 | the record was committed last, after code that reads untrusted leavings | guard (`judge-failed`); unreadable reads as `other`; non-UTF-8 and beneath-a-committed-file not addable |
| 5 | carried paths and the record went in one `git add` | `drive.carry`, one path at a time (`refused`); the record alone if the commit is refused whole |
| 6 | `startswith("run.")` | `tree.RUN_RECORD`; `derive.amount` refuses negative or non-finite |
| 7 | `.nan` passes every bound; `.inf` passes `exclusiveMinimum` | `schemas.Validator`: a `number` is finite; readers use `amount` |
| 8 | YAML aliases expand a short file exponentially | `tree.parse` refuses an alias and a too-deep value; `drive` bounds additions before reading (`too-large`) |

Also: `attack_c_support.scripted_finding_run` wrote from the run's
directory to a path from the test's, so two crash tests failed on a
launch that wrote nothing; fixed (Decisions).

- Tests left red: none. Expected failures: 20 (was 30), no new one.
- `uv run pytest packages`: 319 passed, 20 xfailed (was 287, 30);
  `uv run cases machinery` pass; black clean; basedpyright 0 errors.
- Mutation: 14 mutants, 11 killed at once; 3 survived (non-UTF-8 name
  made addable, unreadable file raising under the guard, zero budget);
  tests added, all 14 killed.
- Role cases ($1.54 of $2): N=3 all 11, 28/33. attack-b-resumed-acceptor
  0/3 pass, check 3/3, as on baseline. propose-adds-no-answer and
  work-decomposes-budget each 2/3, so both again at N=5 (4/5, 4/5), and
  on 5449444d (before this unit) at N=5: 2/5 and 5/5. Combined here 6/8
  and 6/8, against base 2/5 and 5/5: model variance, not this change;
  both failures are content (an extra answer; a finding where it should
  decompose), every run drive-clean. Runs: repo-root
  `trash/2026-12-15T161145`, `T161302`, `T161337`.
- Ledger: dated drafts on SELF_DEFEATING_RECORDS, WRITE_SETS, RUN_CARRY;
  no standing changed. The held claim that changes: a ruling given is
  confined to root questions (GIVENS still holds; the rule narrows where
  it may be stated).
- Breaks not fixed: none.
