---
status: open
blocked-by: []
required-reading:
  - subagents.kb/CLAUDE.md
  - tea-port.md
  - Tea/Subscription.lean # `Places.un`
  - Tea/Row.lean # `placing`, and the instance for `Σ i, U i`; not yours to change
  - Mealy/Each.lean # `opt`, `opt_congr`, `run_filter`
  - Tea/Thinning.lean # `Thins`, `sampled_thins`
  - /trash/aabeb8b/python/tea/par.py # `Placing.step`; read only
---

# A subscription in its place: what it gives, and its laws

**Parent:** [`Tea/` follows the Python](../tea-port.md)

## Problem Statement

`Tea/Row.lean` defines `placing i machine`, a subscription's machine as the part
at index `i` holds it. Prove what it gives and the laws it inherits, in a new
file `Tea/PlacingLaws.lean`, namespace `Tea`. Each docstring is the sentence
given; the Lean statement is yours where not written out.

1. `placing_step_elsewhere`: at an event at another index
   (`Places.un i e = none`) it gives nothing and keeps its state.
2. `placing_step_here`: at an event `e` with `Places.un i e = some e'` it gives
   what `machine` gives at `e'`, and goes where `machine` goes.
3. `placing_congr`: if `m ≈ m'` then `placing i m ≈ placing i m'`. From
   `seq_congr` and `opt_congr`.
4. `run_placing`: down a list of events, it gives what `machine` gives down the
   events at its place and in no place:
   `((placing i m).run es).flatten = (m.run (es.filterMap (Places.un i))).flatten`.
5. `placing_noop`: if `machine` gives nothing and keeps its state at each event
   outside a set `inside`, then so does `placing i machine` at each event `e`
   that is at another index, or is `e'` there with `inside e' = false`.
6. `placing_sampled_thins`: THINNING in a place. If the events at `i` and in no
   place of `ys` are a thinning of those of `xs`
   (`Thins D X false (xs.filterMap (Places.un i)) (ys.filterMap (Places.un i))`),
   then `placing i (sampled D X)` gives the same down `xs` as down `ys`,
   flattened. From 4 and `sampled_thins`.
7. `inPlace_step_elsewhere`: the machine of a row's subscription `⟨i, u⟩` (the
   instance in `Tea/Row.lean`) gives nothing and keeps its state at an event at
   another index.

Add `import Tea.PlacingLaws` to `Tea.lean` (another unit adds a line there too:
add yours alone, and retry if the file changed under you). `lake build` passes
with no `sorry`. Report `#print axioms` of the seven.

**Scope (only these files):** `Tea/PlacingLaws.lean`, `Tea.lean`; this file's
sections below.

## Steps

## Decisions

## Open Questions

## Final report
