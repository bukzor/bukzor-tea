---
status: open
blocked-by: []
required-reading:
  - subagents.kb/CLAUDE.md
  - tea-port.md
  - Tea/FastLayer.lean # the statements; its definitions and proved theorems are not yours to change
  - subagents.kb/2026-12-08-033-the-fast-layer.md # what was proved, and the counterexample that led to the premise
  - /spec/README.md # "Laws", 7, as of `394500c`; read only
---

# The fast layer, started anywhere, of a dense source's stream

**Parent:** [`Tea/` follows the Python](../tea-port.md)

## Problem Statement

The spec restated its law 7 with a premise: the stream is a dense source's, an
event of `D` before the first other event and between each two (`Dense`), so the
host's stream repeats no reading. Under it the law is claimed of a machine
started at its first state just after the same event of both streams.
`Tea/FastLayer.lean` states that as four theorems, each `sorry`:
`readFrom_append`, `Dense.rest`, `readFrom_of_dense`, `sampled_fastLayer_rest`.

1. First try to break `sampled_fastLayer_rest` and `readFrom_of_dense`, by
   `decide` or `#eval` on scratch (`/trash/034k/`), over a dozen short dense
   streams and each place to start in them. If one is false, stop: the smallest
   case goes in Open Questions and its `sorry` stays.
2. Prove the four. `sampled_fastLayer_rest` should be a few lines from the other
   three and `sampled_fastLayer`.
3. Say in the Final report whether `sampled_fastLayer_rest` reads as the spec's
   sentence, or whether a plainer statement of "the rest of both streams after
   the same event" is to be had; do not change the statement, propose it.

`lake build` and `lake test` pass, no `sorry`. Report `#print axioms` of the
four.

**Scope (only these files):** `Tea/FastLayer.lean`, the four proofs and helpers
beside them; `/trash/034k/`; this file's sections below.

## Steps

## Decisions

## Open Questions

## Final report
