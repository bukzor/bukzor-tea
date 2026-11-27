---
managed-by: Skill(llm-subtask)
status: open
required-reading:
  - ./CLAUDE.md
  - ../SPEC.md
  - ../design-space-exploration.md
---

# `elm-style-types`: what does the Elm-style branch really cost and buy?

**Parent:** <https:../design-space-exploration.md> (wave 1)

## Problem Statement

The spec's decision D1 has an "Elm-style" branch: a command holds the function
that turns its reply into a message, and `map` composes functions. The
coordinator has argued (plan, hypothesis 1) that the spec already excludes
this branch. That argument was made on paper by someone who favors the other
branch, so this unit is its advocate: build the strongest Elm-style version
and report honestly how far it gets.

Write the types and enough runtime to test with: `none`, `batch`, `map` for
commands and subscriptions, explicit subscription keys (D2's consequence), and
acceptance program 1: a counter driven by keydown, nested two levels deep,
where the innermost counter also issues one command with a reply (invent a
trivial one, such as "get a random step size").

Questions to settle and report:

- How much less type machinery is this than a first-order design would need?
  Count it. How good is inference (T3) and how readable are the errors for a
  missing handler (T2, F10)? Quote them.
- Q2 says `update` is testable by plain equality on its return value. How
  close can this branch get: a test interpreter that runs the command against
  fake handlers, equality on everything but the function, stable named
  functions instead of closures? Which of these would you actually want?
- Which exact sentences of the spec does this branch violate, and how would
  each have to be reworded to admit it? Is the reworded spec worse, or just
  different?
- What can this branch express that a data-only tag cannot (decoding or
  reshaping a reply at the mapping site, for instance), and does program 1 or
  any acceptance program want it?
- How do explicit subscription keys feel in the nested program? Who picks
  them, and how do children avoid colliding?

**Scope (only these files):** `spikes/elm-style-types/`, this file.

## Steps

## Decisions

## Open Questions

## Final report
