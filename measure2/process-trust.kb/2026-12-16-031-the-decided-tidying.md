# Unit 031: the tidying the sitting decided to implement

Protocol: `../driver-script.kb/CLAUDE.md`. Work in the main tree,
`measure2/`; no clone or copy. Commit by explicit path, one commit per
numbered item, push. Never read under `measure/`.

The owner, 2026-12-16, of the folds and cuts in `../overview.md`:
"Please decide what to do with your suggetions: implement, design,
mothball". The sitting's decisions are the table at the end of this
brief. This unit does the small "implement" ones. Unit 030 (the launch)
follows you in `packages/drive`; finish items 1 to 3 first.

## Code

1. **The old attack tests go.** Sixteen round 1 tests assert that the
   harm happened and so cannot pass on correct code; each is marked
   non-strict in `conftest.py` (`RESTATED`, `BREAKS` or similar) and has
   a twin `test_restated_attack_*` that passes. For each marked test:
   confirm its twin exists and passes, then delete the old test (the
   whole file where nothing else is in it) and its mark. Where a marked
   test has no passing twin, leave it and list it. Report the count of
   known-failure marks before and after.
2. **The stray test files.** Six untracked files under
   `packages/box/tests` and `packages/record/tests` were written by
   agents stopped mid-work; they pass. Make them clean under
   basedpyright and black without weakening an assertion, and commit
   them.
3. **Case results are records, not trash.** `cases` writes each
   invocation's `runs.jsonl` under repo-root `trash/TIMESTAMP/`. Records
   were moved out of `trash/` by unit 029 (`measure2/transcripts/`).
   Write new `runs.jsonl` files beside the transcripts (your choice of
   layout; say it in `cases --help`), move the existing ones there with
   `mv`, and keep unit 029's count of runs on record reading them. The
   corpus runner the same. Scratch stays in `trash/` and is removed as
   now.

`uv run pytest packages -q`, `uv run cases machinery`, black,
basedpyright: clean after each of 1 to 3.

## Paper (`Skill(llm-claims-kb)`; drafts marked `[!DRAFT] agent-authored 2026-12-16, sitting 25182370, vetoable`; run the ledger's checks)

4. **The first real use is flat.** A new claim under
   `problem-solving-process.kb/design.kb/`, derived from
   `goals.kb/scale-follows-trust.md`: the first use on real work is one
   question worked by propose, work and accept, no sub-questions;
   decompose and compose wait for value shown. Evidence to cite:
   `process-trust.kb/acceptor-corpus.md` (no false claim accepted in 96
   runs on unsound items), the carry's mutation pass, and the two role
   cases near 75% (the proposer adding no answer; decomposing over
   budget). In `the-cut-into-deliverables.md`, split deliverable 4 by
   action accordingly (accept; work; propose; decompose and compose),
   as a dated callout.
5. **"Confined" is two claims.** In `../process-trust.claims.md` and the
   ledger claim on the box's view, split T5: a run cannot damage what is
   outside its directory (the probe and the box tests show it), and a
   run cannot send out what it can read (it can: the login file is
   readable and the network open;
   `skipping-the-permission-check-in-the-box.md`, open, the owner's).
6. **The rounds reduce to one attack per deliverable.** A dated section
   at the end of `../process-trust.md` (do not rewrite the plan): what
   remains is, per deliverable, tests that notice planted bugs (done for
   carry), one attack by a non-builder, the owner's own try; the seed
   bars are retired with their result recorded as inconclusive (3 of 6
   silent seeds found). The remaining mutation passes and attacks will
   be launched through the box (unit 030).
7. **The spend line.** The owner: "Please discount the
   btfs-metadata-usage discursion. It's produced solutions and policy
   that will be broadly applicable to all projects on this machine."
   Record it, quoted and marked `[!@bukzor] 2026-12-16, 25182370`, where
   the plan states its caps; units 027, 028 and 029 and the cleanups are
   outside the $120.
8. **`../overview.md`.** Rename its "cuts" to "removals" (the owner
   meant "cut" as the inverse of a fold: one name that is two things).
   Add a section "Cuts" with these, a line or two each, and bring the
   status lines up to date from the reports of units 027 to 029 and
   your own work:
   - `trash/` was three things: scratch, records, work areas.
   - The driver is two: the launch (box, bound, bill, commit of what is
     kept) and the schedule (order, stall). Units need the first only.
   - "Confined" is two: cannot damage, cannot leak (item 5).
   - "Roles" is four deliverables of different strength (item 4).
   - An attack is two: a search for breaks, and the test it leaves; the
     test is not a net for other defects (`seeds-2.md`).
   - "Spend" is four: counted model dollars, the sitting's and its
     units' uncounted tokens, the machine, the owner's time.
   - "Trust" is two: the records are honest; the answers are better
     than one session's (`what-the-trust-argument-does-not-show.md`).
   Then add the decision table below as its last section.

## The sitting's decisions

| Suggestion | Decision | Where |
|---|---|---|
| A unit is a run; the launch cut out of the driver; no sub-agent tool for units | implement | unit 030 |
| A bound is told / warn / stop; reminders inside the run | implement for the launch only; the seven existing bounds stay as built | unit 030 |
| The old attack tests | implement | here, 1 |
| Records out of `trash/` | implement | here, 3 |
| First real use is flat; roles split by action | implement (paper) | here, 4 |
| "Confined" split | implement (paper) | here, 5 |
| Rounds reduce to one attack per deliverable | implement (paper) | here, 6 |
| The per-run copy and the lent git directory replaced by a memory layer and givens as files | design, after unit 030 lands | a design unit |
| One principle stated once (a claim holds when a non-author failed to break it) | mothball | `overview.md` |
| Planted defects measure a checker, as one procedure | mothball | `overview.md` |
| Cases, corpus items and tests as one kind | mothball | `overview.md` |
| The six registers folded | mothball | `overview.md` |

## Steps

- [x] 1 the old attack tests (18938a2b)
- [x] 2 the stray test files (9c5cac5e)
- [x] 3 case results are records (16b097c7)
- [x] 4 to 8 the paper (fac6abf, a2f0441, 120d9e2, f5bb37c)

code items done

## Report

Append below: per item done or not; marks before and after; test
counts; anything you left and why.

### Final report (agent, 2026-12-16)

All eight items done. Commits: 1 `18938a2b`, 2 `9c5cac5e`, 3 `16b097c7`, "code items done" `897d3bd5`, 4 `fac6abf`, 5 `a2f0441`, 6 and 7 `120d9e2`, 8 `f5bb37c` (items 6 and 7 both edit `process-trust.md`; item 5's row-1 edit of the box in `the-cut-into-deliverables.md` is in item 4's commit, one file).

**Marks and counts.** Known-failure marks before: 20 xfailed tests (12 `RESTATED` entries covering 18 tests, `BREAKS` entries for the same 11 files that `RESTATED` shadowed, 2 `LEDGER_BREAKS` in the box). After: 2 (`LEDGER_BREAKS`). The brief's "sixteen" was 18 tests in 12 files; every one had its `test_restated_attack_*` twin collected and passing, so none was left. `BREAKS` is now empty (its 11 entries named deleted files). Suite: 742 passed, 20 xfailed before; 745 passed, 2 xfailed after (the +3 are new tests of item 3). `uv run cases machinery`: 742 passed, 2 xfailed. black clean; basedpyright 0 errors (was 20, all in the six stray files; fixed by annotation and a typed helper `jrun`, no assertion touched).

**Item 3 layout.** `transcripts/runs/<time>.jsonl` (`boxed.home()/runs`, so `$BOXED_TRANSCRIPTS` moves it, as in tests); `trash/<time>/` is removed when empty. Moved with `mv`: 40 invocation records and `corpus-accept-tier2-runs.jsonl` (not counted: not an invocation's, as before). `cases.watch()` reads them: 512 runs, the same 512 lines the old 40 files held. `cases --help` says it. `corpus/accept/run.py` writes there too. Updated the citations in `acceptor-corpus.md` and `known-breaks.md`; frozen unit records keep the old paths. Four old `trash/2026-12-15T*` directories hold other things (scratch, `answer.yaml.orig`) and stay.

**Judgment calls.** (a) `black` run on `corpus` reformatted 148 files; I reverted them with `git checkout -- corpus` and re-applied only my edit to `corpus/accept/run.py` (not in the suite's black scope). (b) The brief's "no false claim accepted in 96 runs": true as 60 + 36, but the hard tier had 2 accepts of true claims with a check that did not show them; `FIRST_USE_FLAT` and `overview.md` say so. (c) `FIRST_USE_FLAT` is in `architecture.kb/`, `standing: agent`, why: SCALE_FOLLOWS_TRUST and the trust-argument claim, not the cut (that would be a cycle; the cut cites it). (d) The spend quote is in `process-trust.md` after "Expected cost", where the $120 is stated. (e) T5 is relabelled T5a in `its-view-and-nothing-else.md`, `carry-from-a-copy.md`, `residual-breaks.md`; dated records keep "T5".

**Ledger checks.** `llm.kb-validate` on `design.kb`: 108 files, 0 errors. `llm-claims-kb-graph`: acyclic (one cycle I made, then removed). `llm-claims-kb-mentions`: 0 unresolved. `llm-claims-kb-ownership --trespass`: 0 over 0 stipulations from `measure2/`; from the repository root both fleet scans crash on `docs/dev/claims.kb/generalized-mvc.md` (no frontmatter), not mine, so the ownership scan was not run over the whole fleet.

**Left.** Nothing in the brief. Untracked and not mine: `process-trust.kb/mutation-{box,drive,record}.md`, `result.json`, `trials-2-haiku/...`. Noted for the owner: the overview's status for deliverables 1, 2 and 5 says the mutation passes are interrupted; those three mutation reports are on disk uncommitted, and I did not read or update the status from them.
