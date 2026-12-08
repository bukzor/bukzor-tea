---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - subagents.kb/CLAUDE.md
  - tea-port.md
  - Tea/FastLayer.lean # the statements; its definitions are not yours to change
  - Tea/Subscription.lean # `sampled`, `eachOf`
  - Tea/Thinning.lean # how `sampled` was reasoned about before
  - Mealy/Each.lean # `run_filter`, `runFrom_append`, `stepsFrom`
  - /spec/README.md # "Laws", 7 (as of `4d1b327`); read only
---

# The fast layer gives what the definition gives

**Parent:** [`Tea/` follows the Python](../tea-port.md)

## Problem Statement

`Tea/FastLayer.lean` states the spec's law 7 as two theorems, each `sorry`:
`sampled_fastLayer` and `fastLayer_of_noop`. Prove both.

1. First try to break them: by `#eval` or `decide` on scratch (`/trash/033k/`),
   on a dozen short streams over a small event type (a reading at the head,
   none, two together, two events with no reading between, an event of both `D`
   and `X`). If one is false, stop: the smallest stream goes in Open Questions
   and its `sorry` stays.
2. Prove each, generalized as it needs to be over the state the machine is in
   and the reading the host last read (`readFrom`), the theorem as stated being
   the instance at the first state. For `sampled` the invariant is that what it
   keeps as its latest is what the host last read.
3. Add `eachOf_fastLayer_differs`: the spec's "and `Each(D)`'s does not": an
   `example` or a theorem that there are a `D` and a stream at which `eachOf D`
   gives different messages at the fast layer's stream than at the stream
   itself, shown on one small stream by `decide`.
4. The spec says where a machine may be started: "just after the same event of
   both streams, or at their heads". If a generalized lemma of 2 says the first
   of those in one sentence, give it a name and a docstring that says so; if
   not, say in the Final report what stands in the way.

Add `import Tea.FastLayer` to `Tea.lean`. `lake build` passes, no `sorry`.
Report `#print axioms` of the theorems.

**Scope (only these files):** `Tea/FastLayer.lean` beneath its definitions and
the two statements, `Tea.lean`, `/trash/033k/`; this file's sections below.

## Steps

- [x] 1. Try to break both: `/trash/033k/Break.lean`, 15 streams over `Nat`
      (`D e := e < 3`, `X e := e % 2 == 0`; 0 and 2 of both), `#eval` and
      `decide`. Both hold on all 15.
- [x] 2. Prove both, generalized over `readFrom`'s `latest` and the state.
- [x] 3. `eachOf_fastLayer_differs`, by `decide` on `D := id`,
      `xs := [true, false, false]`.
- [x] 4. Where a machine may be started: see Final report.
- [x] `import Tea.FastLayer` in `Tea.lean`; `lake build`, `lake test`.

## Decisions

- `Tea/FastLayer.lean` imports `Tea.Thinning` in place of `Tea.Subscription`,
  for `sampled_step_reading`, rather than restating it. `Tea.Thinning` imports
  `Tea.Subscription`, so nothing else changes.
- Both generalized lemmas carry the hypothesis that `latest` is an event of `D`
  or nothing: `readFrom` repeats `latest` before an event not of `D`, and the
  proofs need that repeat to be a reading.

## Open Questions

- The spec's law 7 says the machine may be "started at its first state just
  after the same event of both streams". For `Sampled` that is false:
  `xs = [1, 4, 4]` gives `ys = [1, 4, 1, 4]`; just after the first `4`, from
  `none`, `[4]` gives no sample and `[1, 4]` gives `(1, 4)`
  (`/trash/033k/Break.lean`, by `decide`). It holds at the heads, and for a
  machine that does nothing at `D`. A wording that holds: `sampled_readFrom`.

## Final report

- Proved, no `sorry`, in `Tea/FastLayer.lean`: `sampled_fastLayer`,
  `fastLayer_of_noop`, `eachOf_fastLayer_differs`; with `sampled_readFrom`,
  `runFrom_readFrom_of_noop`, `readFrom_filter`, `sampled_step_other_state`.
  Statements and definitions unchanged.
- `lake build` passes, no warnings from the file; `lake test` exits 0 (every law
  agrees, every trace replays). Lean 4.36.0, 2026-12-08.
- `#print axioms` (`/trash/033k/Axioms.lean`): `sampled_fastLayer`,
  `fastLayer_of_noop`, `sampled_readFrom`, `runFrom_readFrom_of_noop`:
  `[propext]`; `eachOf_fastLayer_differs`: none.
- Step 4: `runFrom_readFrom_of_noop` says the spec's sentence for a machine that
  does nothing at `D`: from the same state (its first among them) just after the
  same event of both streams. For `Sampled` the sentence is false (Open
  Questions); `sampled_readFrom` says what holds: the machine in the stream of
  every event is started at `latest`, what the host last read, and in the host's
  stream at any state if the host has read something, at `none` if not. The
  spec's "at its first state" holds only at the heads.
- `../claims.md`, TEA_PROGRAM: law 7's three theorems added.
