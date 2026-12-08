---
status: open
blocked-by: []
required-reading:
  - subagents.kb/CLAUDE.md
  - tea-port.md
  - Tea/Thinning.lean # yours
  - /spec/README.md # "What the formalization is owed", 1: the wording this states
---

# Prove that the spec's thinning is a thinning

**Parent:** [`Tea/` follows the Python](../tea-port.md)

## Problem Statement

`Tea/Thinning.lean` proves `sampled_thins` of the relation `Thins`, a rule
applied one event at a time. The spec words a thinning otherwise: it keeps every
event that is not of `D`, and of those of `D` at least the latest before each
event of `X`. The file now states that wording as `KeepsLatest`, of a stream
whose events are each marked kept or left out, and states `thins_of_keepsLatest`
with `sorry`. Prove it.

The expected route: generalize over `pending`. Where `pending` is true, the rest
of the marking must keep an event of `D` before its first event of `X` that is
not of `D`; state that as a definition that reads as a sentence, show
`KeepsLatest` gives it after an event of `D` is left out, and prove the general
statement by induction on the marking.

Then the corollary, stated and proved: under `KeepsLatest`, `sampled D X` gives
the same at `Marked.all marked` as at `Marked.kept marked`.

Rules for this unit, beside `subagents.kb/CLAUDE.md`:

- Do not change `Thins`, `sampled_thins`, `KeepsLatest` or the statement of
  `thins_of_keepsLatest`. If it is false as stated, stop and give the marking
  that shows it, in Open Questions: that is the finding worth most. If
  `KeepsLatest` says something other than the spec's sentence, say what.
- Helper lemmas may be added. Each one's statement reads as a true sentence
  (`CLAUDE.md`, working rules 10 and 11).
- Check with `lake build`. No `sorry` in the file at the end; report
  `#print axioms` for both theorems (in a scratch file under the repo-root
  `trash/`).
- Other units work on other files at the same time: touch no file but yours.

**Scope (only these files):** `Tea/Thinning.lean`; this file's sections below.

## Steps

## Decisions

## Open Questions

## Final report
