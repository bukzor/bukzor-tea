---
status: open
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

## Decisions

## Open Questions

## Final report
