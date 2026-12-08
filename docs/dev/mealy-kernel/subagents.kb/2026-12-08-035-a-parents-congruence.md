---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - subagents.kb/CLAUDE.md
  - tea-port.md
  - Tea/Machine.lean # `≈`, `equiv_iff`, `calls`, `obs_step_agree`
  - Tea/Parent.lean # the definition and the statement; neither is yours to change
  - /python/tea/derived/parent.py # as of `2fce49f`; read only
---

# A parent's congruence

**Parent:** [`Tea/` follows the Python](../tea-port.md)

## Problem Statement

`Tea/Parent.lean` defines `parent`, the Python's `Parent`, and states
`parent_congr` with a `sorry`: parents of equivalent rows are equivalent. Prove
it.

A way that should work: by `Machine.equiv_iff`, or by
`Mealy.Machine.Bisim.sound` with the relation of `equiv_iff`'s proof (two states
that show and hold the same and from which every list of messages calls the
same). The one new fact is about `Machine.updates`: from two such states,
`updates` down a list causes the same and leaves two such states. State that as
a lemma beside `updates`, in words the spec could hold, and any other helper
likewise.

`lake build` and `lake test` pass, no `sorry`. Report `#print axioms` of
`parent_congr`. If the statement is false, stop: the smallest case goes in Open
Questions and the `sorry` stays.

**Scope (only these files):** `Tea/Parent.lean`, the proof and helpers beside
it; `/trash/035k/`; this file's sections below.

## Steps

- [x] `updates_agree` (and `update_agree`, its one-message case, from
      `obs_step_agree`) beside `updates`
- [x] `parent_shown`, `parent_update_agree`, `parent_calls` beside `parent`
- [x] `parent_congr` by `Machine.equiv_iff` both ways
- [x] `lake build`, `lake test`, `#print axioms`; `claims.md`

## Decisions

- The relation is written out in each hypothesis (`hshown`, `hcalls`), as
  `obs_step_agree` writes it, not named as a new definition (rule 13).
- `parent_congr` goes through `equiv_iff` rather than `Bisim.sound` on the
  parent: `equiv_iff` already does the bisimulation, so the parent needs only
  its first output and its calls.
- `claims.md`: one sentence for `parent_congr` in the `Tea/` claim, whose
  certificate says no `sorry`.

## Open Questions

None.

## Final report

- `Tea/Parent.lean`: `parent_congr` proved, no `sorry` in the file. Helpers:
  `Machine.update_agree`, `Machine.updates_agree` (beside `updates`),
  `parent_shown`, `parent_update_agree`, `parent_calls`.
- Checks, Lean 4.36.0, 2026-12-08: `lake build` passes; `lake test` passes
  (every law agrees; the seven traces under `/spec/*/traces/` replay).
- `#print axioms` (`/trash/035k/Axioms.lean`): `Tea.parent_congr` and
  `Tea.Machine.updates_agree` depend on `[propext]`.
- `../claims.md`: the `Tea/` claim names `parent_congr`.
- No deviations from the brief.
