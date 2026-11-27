---
managed-by: Skill(llm-subtask)
status: open
required-reading:
  - ./CLAUDE.md
  - ../SPEC.md
  - ../design-space-exploration.md
---

# `effect-flavor`: does Addendum A.3 compile and behave?

**Parent:** <https:../design-space-exploration.md> (wave 1)

## Problem Statement

The spec's Addendum A.3 sketches an Effect flavor adapter (`fromEffect`,
`fromStream`, `toEffect`) and says outright that none of it has been compiled
and that the names must be checked against the Effect version in use. P5 and
P6 rest on these three functions being small and correct, and two acceptance
bullets rest on program 3 running identically under plain and Effect handlers.

Install the current `effect` release, copy the A.1 types and the A.3
functions into a spike, and make them compile under strict TypeScript with the
fewest changes. Then test behavior under `node --test`.

Questions to settle and report:

- What had to change from the sketches, and why? Give the final code.
- Cancellation: does calling the returned `Cancel` interrupt the fiber and run
  its finalizers, for both a handler and a stream source? Does `toEffect`
  call the plain handler's cancel when the Effect is interrupted?
- Does requiring an error type of `never` really force every failure to be
  mapped to a reply at compile time (D3)? What about defects (a thrown
  exception inside `Effect.sync`): where do they go?
- A reply after cancel: can `fromEffect` or `fromStream` still call `reply`
  once cancelled? Should the core guard against it, or the adapter?
- Round trip: lift a plain handler with `toEffect`, wrap it back with
  `fromEffect`. Is behavior preserved, including cancel?
- Write one command handler twice, plain (promises) and Effect, behind the
  same command type, and show one test body passing against both. An
  in-memory store can stand in for IndexedDB.
- P5's bundle claim: is there any way the plain build could pull in Effect,
  given how the packages would be split?
- Does the Effect version matter (the sketches say v3)? Note which you used.

**Scope (only these files):** `spikes/effect-flavor/`, this file.

## Steps

## Decisions

## Open Questions

## Final report
