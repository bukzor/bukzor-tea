---
managed-by: Skill(llm-subtask)
status: done
blocked-by:
  - 2026-12-13-000-ratchet-package.md
required-reading:
  - first-system.kb/CLAUDE.md
  - first-system.md
  - problem-solving-process.kb/design.md
  - packages/ratchet/src/ratchet/schema/question.jsonschema.yaml
  - CLAUDE.md
---

# The first question, seeded from `measure/`

**Parent:** <https:../first-system.md> (wave 2)

## Problem Statement

Pose the one question the first hand-driven pass will work. It should be
real (the re-attempt at `measure/` needs its answer), small enough that
propose, work and accept each fit in 30 minutes, and likely to end in a
kept failure, because the process's claim that failures are kept and stop
being retried is the one most worth testing first.

The coordinator's candidate: whether the tokens an agent spends making a
change measure the cost of that change. `measure/` tried this and, per the
process ledger's account of what lost and why, it did not hold. Check that
account against `../measure/` (never `../measure/held-out/`); if the
candidate is wrong or a better first question exists, pose the better one
and say why in Decisions.

Write `questions/q=<slug>/question.yaml` per the schema: the question in one
sentence a stranger could answer; a `result-form` that says what a result
would look like (so it is not underdefined); `givens` naming the files of
`../measure/` an answerer needs, each at the commit that last changed it;
the budget. The givens are the answerer's whole view, so include what is
needed to answer and leave out what merely surrounds it. Do not write
`need.yaml` (it is the owner's) and do not propose answers.

Finish with `uv run ratchet lint` clean from `measure2/`.

In the Final report, name up to three other questions from `measure/` that
would make good second questions, one line each.

**Scope (only these files):** `questions/q=<slug>/question.yaml`, this file.

## Steps

- [x] Read the required reading; check the ledger's account
  (`MEASURE_RESEATED`, `MEASURE_RECORD`) against `../measure/harness/PILOT.md`
  and `../explainer.kb/measure.kb/questions.kb/050-what-is-not-known.md`
- [x] Write `questions/q=context-tokens-tell-sides-apart/question.yaml`
- [x] `uv run ratchet lint` clean; `ratchet next` lists one propose

## Decisions

- **Sharpened the candidate, did not replace it.** "Do tokens measure the
  cost of a change?" has no ground truth for cost to compare against (that
  is `MEASURE_RESEATED`'s open question), so as put it is underdefined and
  would only decompose. Its testable core is whether the token measure tells
  the sides of a pair apart above its own noise, at the pilots' 5 runs a
  side. That has a yes/no result computable from two data files in minutes.
- **The ledger overstates `measure/` slightly.** PILOT.md finds tokens
  noisy at 5 repetitions at both sizes (1 of 8 cells clears the margin),
  not invalid: it says 20 repetitions resolve 6 of 8, at about $1,840. The
  question asks exactly what PILOT.md showed, so its likely finding (no, 1
  of 8) is a refutation of the hopeful answer.
- **Context tokens, not total.** Context is the harness's chosen unit and
  the less noisy one; refuting the favourable measure is the stronger test.
- **Givens are the two run files only.** The question defines both
  measures, so `report.py` is not needed, and `PILOT.md` holds the answer,
  which would let a worker copy instead of compute.

## Open Questions

- Whether a failure is kept depends on someone proposing "yes". The driver
  may want propose to write both answers (`several-answers`).

## Final report

`uv run ratchet lint` clean; pytest 59 passed; black clean; basedpyright 0
errors (97 warnings). Result: `questions/q=context-tokens-tell-sides-apart/question.yaml`.
Deviation: the candidate sharpened, per Decisions. Second questions:

1. Does the cost the changer searched for callers (`longer-cool`, 4 of 5
   runs on side a) recur wherever a changed function is public? (`PILOT.md`)
2. Does the scorer's count, computed by `measure/src/`, agree with the
   owner's 28 verdicts on which side is simpler? (`measure/pairs.tsv`)
3. Of the three-price theory's nine committed predictions, which failed,
   and do any two failures share a cause? (`measure/formalization.md`)
