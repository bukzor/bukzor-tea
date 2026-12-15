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
