---
managed-by: Skill(llm-subtask)
status: done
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

- [x] 1. Try to break both: `/trash/034k/Break.lean`, 12 dense streams over
      `Nat` (`D e := e < 3`, `X e := e % 2 == 0`), every start after an event
      not of `D` (21), and `readFrom_of_dense` from `none` and each reading. All
      12 are `Dense` and both hold, by `decide`.
- [x] 2. Prove the four, with one helper, `denseAfter_append`.
- [x] 3. Whether `sampled_fastLayer_rest` reads as the spec's sentence: Final
      report.

## Decisions

- `sampled_fastLayer_rest` is `readFrom_of_dense` on `Dense.rest`, then
  `sampled_fastLayer` at `rest`; it does not use `readFrom_append`, which is
  what says its left side is the rest of the host's stream.

## Open Questions

## Final report

- Proved, no `sorry`, in `Tea/FastLayer.lean`: `readFrom_append`, `Dense.rest`,
  `readFrom_of_dense`, `sampled_fastLayer_rest`; helper `denseAfter_append`.
  Statements and definitions unchanged.
- `lake build` passes with no warning or `sorry`; `lake test` exits 0, every law
  agreeing and every trace replaying. Lean 4.36.0, 2026-12-08.
- `#print axioms` (`/trash/034k/Axioms.lean`): all five `[propext]`.
- `../claims.md`, TEA_PROGRAM: `sampled_fastLayer_rest` added.
- Step 3: the statement is true but reads as the spec's sentence only with
  `readFrom_append` in hand: its left side,
  `readFrom D (lastRead D none (pre ++ [e])) rest`, is "the rest of the stream
  the host gives" only by that lemma, which the statement does not cite. A
  plainer statement is to be had, about the host and not about `Sampled`:
  `Dense D (pre ++ e :: rest) → D e = false → fastLayer D (pre ++ e :: rest) = fastLayer D (pre ++ [e]) ++ fastLayer D rest`
  ("of a dense source's stream, the host's stream after an event not of `D` is
  the host's stream of the rest"). It follows from `readFrom_append` and
  `readFrom_of_dense`, and with it the started-anywhere law of any machine is
  the at-the-heads law at `rest`: `sampled_fastLayer` and `fastLayer_of_noop`
  alike, with no theorem per machine. Proposed, not made.
