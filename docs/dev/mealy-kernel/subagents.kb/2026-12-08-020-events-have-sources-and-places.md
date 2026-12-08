---
status: open
blocked-by: []
required-reading:
  - subagents.kb/CLAUDE.md
  - tea-port.md
  - Tea/Subscription.lean
  - Tea/RunLaws.lean
  - Tea/SubscriptionLaws.lean
  - Tea/RunExamples.lean
  - /trash/aabeb8b/python/tea/par.py # `Placing.step`: what `un` formalizes; read only
---

# Whether an event is of a source is the events' to say, and so is its place

**Parent:** [`Tea/` follows the Python](../tea-port.md)

## Problem Statement

`Tea.Subscription` has a field `isOf : E → S → Bool`, whether an event is of a
source. It is no property of a type of subscriptions: two parts of a row have
two types of subscriptions and one world. Stage 2 needs it apart, and needs a
second thing of events, their places. Refactor, changing no theorem's meaning.

1. In `Tea/Subscription.lean`, remove `isOf` from `Subscription`, and add two
   classes, each with a docstring that reads as a sentence:

   ```lean
   /-- Whether an event is of a source, in no place or in any. -/
   class Sources (E S : Type) where
     isOf : E → S → Bool

   /-- Events that may be placed. `un i e` is `e` as the part at index `i` of a
       row is given it: `e` itself if it is in no place, what it places if it is
       at `i`, and nothing if it is at another index.
       `python/tea/par.py`, `Placing.step`. -/
   class Places (E : Type) where
     un : Nat → E → Option E
   ```

2. `Tea/RunLaws.lean`: `Run_step_unheld` takes `[Sources E S]` and says
   `Sources.isOf e s` where it said `isOf U e s`. Nothing else of it changes.
3. `Tea/SubscriptionLaws.lean`: the instance for `Builtin holds` loses `isOf`.
   `holds` is whether an event is of a class in no place, which is not `isOf`:
   an `Each` gives no placed event. So `builtin_noop` and
   `Run_step_unheld_builtin` take `[Sources E K]` and one named hypothesis, that
   an event `holds` says is of a class is of that source:
   `(of_holds : ∀ k e, holds k e = true → Sources.isOf e k = true)`. Their
   conclusions do not change.
4. `Tea/RunExamples.lean`: its instance loses `isOf`. Add nothing unless the
   build needs it.
5. `lake build` and `lake test` pass, no `sorry`. Report `#print axioms` for
   `Run_step_unheld`, `builtin_noop` and `Run_step_unheld_builtin`.

Do not touch `Tea/Run.lean`, `Tea/RunTerm.lean`, `Tea/Thinning.lean`,
`Tea/Machine.lean` or `Tea.lean`. If one of them needs a change for the build,
stop and say which and why.

**Scope (only these files):** `Tea/Subscription.lean`, `Tea/RunLaws.lean`,
`Tea/SubscriptionLaws.lean`, `Tea/RunExamples.lean`; this file's sections below.

## Steps

## Decisions

## Open Questions

## Final report
