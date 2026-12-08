---
status: open
blocked-by: []
required-reading:
  - subagents.kb/CLAUDE.md
  - tea-port.md
  - /docs/dev/formalization.md # the account the library states; read the claims the brief names
  - Mealy/Machine.lean # `TraceEq`, `Bisim.sound`, `TraceEq.of_map`, `bisim_iff_traceEq`
  - Tea/Machine.lean # yours
  - /spec/README.md # "Composition": the paragraph that defines `≈`
---

# Prove that the spec's two clauses say `≈`

**Parent:** [`Tea/` follows the Python](../tea-port.md)

## Problem Statement

`Tea/Machine.lean` states `Tea.Machine.equiv_iff` with `sorry`: the account's
EQUIV. Prove it.

Rules for this unit, beside `subagents.kb/CLAUDE.md`:

- Do not change a definition or a theorem's statement. If one is false or cannot
  be proved as stated, stop and say so in Open Questions, with the
  counterexample or the obstacle: that is the finding worth most.
- Helper lemmas may be added in the file. Each one's statement reads as a true
  sentence about the thing (`CLAUDE.md`, working rules 10 and 11): prefer more,
  simpler lemmas to one dense proof.
- Check with `lake build`. End with no `sorry` in the file, and report the
  output of `#print axioms` for each theorem named (run it in a scratch file
  under the repo-root `trash/`, not in the library).
- Other units are proving other files of `Tea/` at the same time: touch no file
  but yours.

**Scope (only these files):** `Tea/Machine.lean`; this file's sections below.

## Steps

## Decisions

## Open Questions

## Final report
