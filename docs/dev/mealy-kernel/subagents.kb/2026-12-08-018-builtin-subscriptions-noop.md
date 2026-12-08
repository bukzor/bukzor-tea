---
status: open
blocked-by: []
required-reading:
  - subagents.kb/CLAUDE.md
  - tea-port.md
  - docs/tea.md # what the library is, and what differs from the Python on purpose
  - Tea/Subscription.lean # read only
  - Tea/SubscriptionLaws.lean # yours
  - Tea/RunLaws.lean # `Run_step_unheld`, whose hypothesis `noop` these discharge; read only
  - Tea/RunExamples.lean # its instance of `Tea.Subscription`; read only
---

# Prove that `Each` and `Sampled` do nothing at an event of none of their sources

**Parent:** [`Tea/` follows the Python](../tea-port.md)

## Problem Statement

`Tea/SubscriptionLaws.lean` states `eachOf_noop` and `sampled_noop` with
`sorry`. Prove them.

Then show they discharge the hypothesis of `Run_step_unheld` for a type of
subscriptions built of the two: in the same file, define the smallest such type
over any events `E`, with classes taken from a type `K` with decidable equality
and a test `holds : K → E → Bool` (`each c`, `sampled d x`, its messages an
event or a sample, and its instance of `Tea.Subscription`), and prove the `noop`
hypothesis for it as a theorem, stated so that `Run_step_unheld` applies to it
with no hypothesis left but `unheld`.

Report `#print axioms` for each theorem (in a scratch file under the repo-root
`trash/`). Do not add the file to `Tea.lean`.

Rules for this unit, beside `subagents.kb/CLAUDE.md`:

- Do not change a definition or a statement outside your file list. If the Lean
  gives otherwise than the Python, do not mend it: stop and report the case,
  with both results. That is the finding worth most.
- Check with `lake build`. No `sorry` in your files at the end.
- Other units work on other files at the same time: touch no file but yours.

**Scope (only these files):** `Tea/SubscriptionLaws.lean`; this file's sections
below.

## Steps

## Decisions

## Open Questions

## Final report
