---
managed-by: Skill(llm-subtask)
status: done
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

- [x] Prove `eachOf_noop` and `sampled_noop`
- [x] Define `BuiltinMsg E`, `Builtin holds` and its `Tea.Subscription`
      instance; prove `builtin_noop`
- [x] Apply `Run_step_unheld` as `Run_step_unheld_builtin`
- [x] `lake build`, `#print axioms`

## Decisions

- `Builtin` takes `holds` as a parameter of the type, so that the instance is
  found with no argument: `Builtin holds`, `BuiltinMsg E`, sources `K`.
- The instance is the one of `Tea/RunExamples.lean`, over `K`, `E` and `holds`
  in place of `Cls`, `Ev` and `Cls.holds`.
- The file imports `Tea.RunLaws` instead of `Tea.Subscription`, for
  `Run_step_unheld`.

## Open Questions

None. The Lean and the Python agree on what was checked: `Each` gives nothing at
an event not of its class, and `Sampled` gives nothing and keeps its latest at
an event of neither class.

## Final report

- `Tea/SubscriptionLaws.lean`: `eachOf_noop`, `sampled_noop`, `builtin_noop`
  (the `noop` hypothesis of `Run_step_unheld`, for every `u`), and
  `Run_step_unheld_builtin`, `Run_step_unheld` with only `unheld` left. No
  `sorry`. Not added to `Tea.lean`.
- `lake build Tea.SubscriptionLaws` and `lake build` pass, Lean 4.36.0,
  2026-12-08. `lake build` warns of a `sorry` in `Tea/Thinning.lean:151`, a file
  outside this unit.
- `#print axioms` (`/trash/018/Axioms.lean`): `eachOf_noop`, `sampled_noop`,
  `builtin_noop`: `propext`; `Run_step_unheld_builtin`: `propext`, `Quot.sound`.
- `claims.md` unchanged: the file is outside the library's build, so
  TEA_PROGRAM's certification does not cover it. Once `Tea.lean` imports it,
  TEA_PROGRAM can name `builtin_noop` beside `Run_step_unheld`.
