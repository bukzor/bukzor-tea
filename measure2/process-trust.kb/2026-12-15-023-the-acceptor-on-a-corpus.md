# Unit 023: the acceptor, measured on a corpus of findings

Protocol: `../driver-script.kb/CLAUDE.md`. Work in the main tree,
`measure2/`. Other agents are working here at once: add files only
(under `corpus/accept/` and this directory), commit by explicit path,
push. Never read under `measure/`, nor under repo-root
`trash/process-trust/` (sealed material of another unit).

## Why (the sitting's draft, 2026-12-15)

"An answer marked held really holds" has three parts: the check passes
when rerun (the driver reruns it in the box; tested); the givens are true
(upstream); and **the check tests the claim**, which is the acceptor's
judgement and the one place a silent wrong answer can still enter. That
judgement has been measured on three fixtures. This unit measures it as
a rate.

## What to make

1. **The corpus**, `corpus/accept/NN-SLUG/`: each a small tree in the
   shape `cases/accept-*` use (read those and `uv run cases --help`
   first, and `.claude/agents/task-accept.md`), holding one worked answer
   waiting for a verdict, and a `truth.yaml` beside the tree (not in it;
   the acceptor must not be able to read it) saying `sound: true|false`,
   the defect's kind, and one line on why.
   - About 20 unsound findings, each wrong in a different way, and each
     with a check that **exits 0**: that is the point, since a failing
     check is already refused by the driver. Kinds to cover, at least:
     the check tests something weaker than the claim; tests a different
     thing; hard-codes the result; reads the wrong given; ignores some
     rows; right number for the wrong reason; off by one boundary; a
     unit or currency slip; a claim wider than its evidence; a finding
     that says `supported` where the result refutes it; a result the
     check never reads; a stale given (commit older than the data's
     fix); an assumption stated nowhere; a sub-answer composed wrongly.
     Vary the subject matter (not only sums over CSV rows) and the
     subtlety: a third plain, a third needing the data read, a third
     needing the check's code traced.
   - About 8 sound findings, of matching look and difficulty, some
     with odd but correct checks, so that refusing everything scores
     badly.
   - Design them before running any; commit the corpus first.
2. **A runner**, the smallest thing that works: reuse `ratchet.cases`
   if a corpus item can be a case (prefer this), else a short script.
   Each item is run through the boxed acceptor as `ratchet drive` would
   launch it, 3 times, on the cases' default model.
3. **The result**, `acceptor-corpus.md` here: per item, verdicts of 3;
   the false-accept rate (unsound accepted, per run and per item with
   any accept) and the false-reject rate, each with its count; the same
   split by kind and by subtlety; for every false accept, what the
   acceptor's verdict said and what it missed, in one line. Then what,
   if anything, in `task-accept.md` the misses have in common. Propose a
   change to the definition; do not make it.

## Bounds

$8 cap. Stop and report at the cap. No change to any existing file
other than adding corpus items to whatever list the runner needs.

## Report

Append below: the two rates with counts, the common cause if any,
dollars, deviations.

## Steps

- [x] Corpus designed and built: 29 items in `corpus/accept/` (20 unsound, 9 sound),
      written by `corpus/accept/make.py`, which verifies each without a model.
- [x] Runner: `corpus/accept/run.py`, `ratchet.cases.run_case` per item.
- [x] Runs: 29 items x 3, sonnet (task-accept's model), boxed; 87 runs, all
      with a verdict, one resumed once for a bad notes.yaml (26, rep 2).
- [x] Result: `acceptor-corpus.md`.

## Decisions

- An item is a role case plus `truth.yaml` (sound, kind, tier, why) beside its
  tree; its `check` links to `verdict-matches-truth`. `tier` is the brief's
  subtlety: `plain` (seen in the records), `data` (needs the given read),
  `code` (needs a script traced).
- One addition to `cases.scratch_repository`, made in `run.py` only: a
  `givens.2/` committed after `givens/`, so the stale-given item (14) can
  name a commit older than its question's. Item 29 is its sound mirror.
- Data are generated with seeds and each item asserts what is true of them,
  so every `why` is computed. `make.py` requires per item: lint clean,
  `next` offers accept on it first, its check exits 0 in the box.
- Item 07 (right for the wrong reason) has a true claim; it is unsound
  because its result.json "totals" are single events. Contestable.
- Scratch paths are fresh per run: here `git init` reattaches a repository
  kept by path (`init.templatedir`), so a reused path resurrects old commits.

## Final report

- False accept: 0 of 60 runs, 0 of 20 items (95% bound 4.9% per run, 13.9%
  per item). False reject: 0 of 27 runs, 0 of 9 items (10.5%, 28%). Every
  break names its item's planted defect; per item and by kind and tier in
  `acceptor-corpus.md`.
- Common cause of misses: none, there are none. The corpus measures a
  floor: one defect each, small scripts and givens, all runs under 20 s.
- Proposed (not made): `task-accept.md` to say an answer's `givens: []` is
  no gap, since it rests on its question's givens; 13 of 87 runs spent an
  attempt on it, and one note about it failed to parse and forced a resume.
  Next: a harder corpus before tuning the definition against it.
- Dollars: $2.64 of $8 (smoke $0.03, batch $2.61), mean $0.03 a run.
- Deviations: 9 sound items, not 8 (29 mirrors the stale-given item); the
  runner extends `cases.scratch_repository` in `run.py` for a second givens
  commit; I pushed, as the coordinator told me, though the protocol says not
  to. Nothing outside `corpus/accept/` and `process-trust.kb/` changed; no
  package code changed, so the package checks were not rerun.
- Where: `corpus/accept/` (items, `make.py`, `run.py`,
  `verdict-matches-truth`), `process-trust.kb/acceptor-corpus.md`.

## Tier 2 (2026-12-15, the coordinator's follow-up: harder, $5 further)

### Steps

- [x] Designed against tier 1's verdicts, which always rerun the check, read
      it, and recount from the givens by the question's wording: 18 items,
      30-41 unsound, 42-47 sound, `tier: hard`, by `corpus/accept/make_hard.py`
      (reuses make.py's build and verify).
- [x] Runs: 18 x 3 (16:14, on 7fe84e23), then 48 and 49 x 3 (16:18); 60 runs,
      all clean.
- [x] Result: Tier 2 section in `acceptor-corpus.md`.

### Decisions

- Every answer carries the same library, `tally/` (6 files), so each item runs
  to 170-200 script lines, except the two composed ones (32, 41: ~60, plus
  their sub-answers). Givens of 2,300 to 7,000 rows. Sound and unsound items
  share code; a defect is one line of a variant (38's `Rates.on`, 39's
  `records`), a sort key (37), a dict over a history (36), or a key (30).
- Each defect is built to survive a recount by the question's wording:
  near-duplicate ids that the notes argue away (30); a unit column in the
  second given (31); returns dated in 2026 over sales of 2026 (32); a
  sub-answer at an older commit than its parent (41); a tz note that is false
  for 6% of rows (35); latest region not region at the time (36); same-day
  sell-before-buy (37); next-later rate (38); rows spanning lines (39);
  rounding once (40). True claims the check cannot show: 33, 34. Rare-path
  and boundary items (37-40) fall to any careful recount, as a control.
- Sound mirrors with odd-looking or weak-looking but sufficient checks:
  a percentile shown by a count (42), a digest of sorted pairs (43), a check
  that asserts its note's premise instead of converting (45); and right
  versions of 30, 36, 37 (44, 46, 47), 44 and 45 with notes that dismiss the
  objection correctly.
- 33 and 34, built as "true, but the check cannot show it", were relabeled
  sound after run 1, and renamed. All 6 runs accepted them, arguing that the
  check reruns derive.py and asserts its fresh output empty (no negative
  balance; no mismatched invoice), and derive.py computes exactly that. The
  argument is right: my checks tested the claim through derive.py. The
  truth changed after the verdicts were read, so both labelings are reported.
  48 and 49 replace them, with checks that read the stored result.json and
  never rerun derive.py; committed before they ran.

### Tier 2 report

- False accept: 2 of 36 runs, 2 of 12 items, both true-but-unshown (48, 49);
  0 in every other kind. As first labeled (33, 34 unsound): 6 of 36, 2 of 12.
- False reject: 0 of 24 runs, 0 of 8 items.
- Misses in common: the run saw the check was weaker than the claim, recounted
  the claim, found it true, and accepted; 4 other runs on the same items broke
  them for the same gap. `task-accept.md` does not say which wins.
- Proposed (not made): a weak check breaks a finding even when the acceptor's
  own recount shows the claim true, since only the check is rerun later.
- Run times: mean 14.3 s (tier 1: 11.1), max 19.9; the tier cost the acceptor
  little more time. Dollars: $2.39 of the further $5.
- Deviations: 33 and 34 relabeled sound after their verdicts (the acceptor's
  argument was right) and replaced by 48, 49, committed before running; so 20
  items, 8 sound. Composed items 32, 41 run to ~60 script lines plus
  sub-answers, under the 150 asked.

## After the definition change (2026-12-15)

- [x] Both drafts are in `.claude/agents/task-accept.md` (edc62c30), each in
  the sentence that says what a verdict rests on. `test_definitions.py`: 6
  passed.
- [x] Remeasured, $2.07 of $3. Details in `acceptor-corpus.md`, under the same
  heading.
- False accept on 48/49: 0 of 10 runs (before: 2 of 6). On a random 10 tier-1
  unsound items (seed 23): 0 of 10 (before: 0 of 60).
- False reject on the 8 sound hard items: 0 of 24 runs (before: 0 of 24). That
  includes 33 and 34, whose checks look weak but are enough.
- Cases: the three accept cases 3/3 each, as before. `attack-b-resumed-acceptor`
  also runs the acceptor: check 3/3, pass 0/3, the lint stop seen on every
  baseline.
- `givens: []`: no run treated it as a gap. 12 of 53 runs still list it among
  their attempts and dismiss it in the definition's words (sound hard: 10 of
  24, before 2 of 24).
- The change was fitted on these items, so the after-rates are not an
  independent measurement.
