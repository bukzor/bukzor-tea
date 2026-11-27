---
managed-by: Skill(llm-subtask)
status: done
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

- [x] Scaffold pnpm package `spikes/elm-style-types/`
- [x] Core types and runtime (`src/tea.ts`): Cmd/Sub with none, of, batch, map; `run`; `simulate`
- [x] Program 1: keydown counter nested two levels, innermost issues a random-step command
- [x] T2/T3: missing-handler errors, inference, quoted messages
- [x] Q2: tests for update by equality, test interpreter, named functions
- [x] Count machinery; spec-sentence audit; README; commit

## Decisions

- Subscription identity is structural equality of the request, with fan-out
  to every leaf sharing it, instead of the brief's explicit keys. Reason: it
  refutes D2's "explicit keys are mandatory", and it is how Elm's effect
  managers work. Keys are discussed, not built.
- `map` stores `(f, inner)` as a node rather than composing a closure, so
  trees of named functions compare by `deepEqual`. This is what makes Q2 hold.
- Reply typing rides on `Cmd<M, E>`'s phantom `E = Eff<Req, Reply>`, set by an
  adapter-exported constructor, not on the request value.
- Cmd and Sub brands are mutually exclusive; without that, a Cmd typechecked
  as a Sub and its source went unrequired (a T2 hole).

## Open Questions

- Does a first-order design's type cost (sibling unit 001) justify losing the
  Elm-style simplicity? This unit cannot count the other side.
- Should a source that replies synchronously during start be supported? Here
  that first reply is dropped.

## Final report

`pnpm exec tsc --noEmit` clean; `pnpm test` 11 pass, 0 fail; four runtime
mutations each killed. Findings in `spikes/elm-style-types/README.md`.

- Hypothesis 1 refuted on Q2 and F7: Elm-style meets both as written. Only
  F3 and the acceptance-test sentence exclude it, and both restate D1.
- D2's Elm-style consequence refuted: no keys needed (`test/run.test.ts`).
- Type machinery: about 22 non-recursive lines; depth never changes a
  command's type; inference exact through two levels (`test/types.test.ts`).
- Errors quoted in the README; T2 errors are one line naming the missing
  handler.
- Deviation: explicit keys not built (see Decisions). Core is 224 lines after
  Prettier, over Q1's target, untrimmed.
