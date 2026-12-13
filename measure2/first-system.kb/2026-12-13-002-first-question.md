---
managed-by: Skill(llm-subtask)
status: open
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

## Decisions

## Open Questions

## Final report
