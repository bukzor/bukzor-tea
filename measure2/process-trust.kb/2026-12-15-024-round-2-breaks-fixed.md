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
- [ ] Final report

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
