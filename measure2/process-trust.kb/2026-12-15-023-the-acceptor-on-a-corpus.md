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
- [ ] Runs: 29 items x 3, sonnet (task-accept's model), boxed.
- [ ] Result: `acceptor-corpus.md`.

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
