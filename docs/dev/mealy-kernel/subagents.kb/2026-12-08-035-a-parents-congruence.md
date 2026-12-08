---
managed-by: Skill(llm-subtask)
status: open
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

## Decisions

## Open Questions

## Final report
