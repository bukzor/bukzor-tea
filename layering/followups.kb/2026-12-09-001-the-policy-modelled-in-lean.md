---
managed-by: Skill(llm-subtask)
status: open
required-reading:
  - layering/followups.kb/CLAUDE.md
  - layering/benefits.md
  - layering/policy.md
  - layering/kids-finance.md
---

# The policy modelled in Lean: which rules bear which benefit

**Parent:** <https:../followups.md> (wave 1)

## Problem Statement

`layering/benefits.md` says which rules of the policy bear which benefit.
Each arrow there claims two things (BEARS): the benefit holds in every
layering that keeps the rules named, and each rule named is needed, by a
counter-model that keeps the others and loses the benefit. All of it is
reasoned on paper and held `?+`. Prove what can be proved, in Lean 4 (`lean`
and `lake` are installed; `layering/hosts.d/lean/` has working projects to
copy the setup from).

The owner's purpose: when a rule of the policy shows a cost, to know exactly
which benefits rest on it, so that a rule is never dropped without seeing
what goes with it. The owner reads Python and prose fluently and does not
read Lean. So the Lean is written to be checked, and a page is written to be
read.

Build, under `layering/lean/`:

- **A small model**: a finite set of layers; the relations the benefits page
  defines under "Terms" (declares, reaches, names, holds); what the model
  needs of facades, types passed on and wrapped. Mathlib is not needed and
  should not be pulled in; keep the build fast.
- **Each rule as a hypothesis** on a layering, named by the policy's label.
- **Theorems, in this order**, stopping where the hour does:
  1. ALONE, with a counter-model for each of its rules.
  2. CONTAINED, as the benefits page now words it, with the counter-model
     its comment gives; and the measured case of kids' finance as a model in
     which the stop never applies (every layer above a wrapper declares the
     wrapped layer too, EXIT).
  3. WIRING from SKIP and EDGE_USED.
  4. Any of the rest that is a fact about the graph. DETERMINED, BOUNDED and
     ROLE_HOLDS need a model of effects or values; attempt one only if the
     first three are done.
- **A page**, `layering/lean/README.md`, for the owner: per benefit, in plain
  words, what was proved, under exactly which rules, what each counter-model
  shows, and anything the proof found that the paper argument had wrong
  (a rule that turned out unneeded, a rule missing, a benefit that had to be
  reworded to be true). That last part is the most valuable thing you can
  return. Give each statement in prose beside the Lean name that proves it.
- **`layering/lean/check.sh`**: builds it, with no `sorry` and no warning.

Do not edit `benefits.md`; the coordinator re-marks it from your page.

**Scope (only these files):** `layering/lean/`, this file.

## Steps

## Decisions

## Open Questions

## Final report
