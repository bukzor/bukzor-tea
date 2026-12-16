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
- [ ] 4 to 8 the paper

code items done

## Report

Append below: per item done or not; marks before and after; test
counts; anything you left and why.
