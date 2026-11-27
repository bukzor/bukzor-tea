---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - ./CLAUDE.md
  - ../SPEC.md
  - ../design-space-exploration.md
  - ../../../spikes/first-order-types/README.md
  - ../../../spikes/first-order-types/src/tea.ts
  - ../../../spikes/elm-style-types/README.md
  - ../../../spikes/elm-style-types/src/tea.ts
---

# `constructor-tags`: can a tag be a constructor that is also data?

**Parent:** <https:../design-space-exploration.md> (wave 2)

## Problem Statement

Two finished spikes built the two branches of D1 in TypeScript, and each has
what the other lacks. First-order commands are plain data, so they compare
and serialize with no discipline, but `wrap` changes the command's type at
each level and a wrong tag is reported nine levels deep. Elm-style types are
about 22 non-recursive lines and a wrong mapper is reported on the line that
is wrong, but equality holds only if every mapper is a named module-level
function, which nothing enforces, and commands cannot be serialized. In both,
every mapper the acceptance program needed was exactly
`x => ({type: K, value: x})`.

Test the hybrid that observation suggests: the only thing a command or
subscription may be mapped with is a message constructor made by a core
helper (say `const Step = variant<"Step", number>()`), which is a function to
the type checker and carries its tag as a readable property. The runtime
stores the tag, not the function, so the value stays data; the types see
`(reply: R) => Msg`, so they stay simple. Build it far enough to run
acceptance program 1 (a counter driven by keydown, nested two levels deep,
the innermost also issuing one command with a reply) and to compare with the
two finished spikes.

Questions to settle and report:

- Does it work? Can the types reject an arbitrary closure as a mapper while
  accepting a constructor, and what does that error say? Quote it.
- Are the errors for a wrong tag, a forgotten wrap, a missing handler and a
  parent that forgets a child message better or worse than each finished
  spike's? Quote them side by side.
- Is the value really data: does `structuredClone` round-trip a nested
  command, and does `deepStrictEqual` hold with no naming discipline?
- A keyed child list needs an id beside the value. How does a constructor
  with a bound id stay data?
- How many lines of types does it need, against 128 and about 22?
- Does defining messages through a helper violate F11 (style-neutral) or T3
  (few annotations)? Show what the message type declarations look like.
- What does this shape give up that each pure branch has?

**Scope (only these files):** `spikes/constructor-tags/`, this file.

## Steps

- [x] Package scaffold (TS 5.9.3, strict, same flags as first-order-types)
- [x] Core `src/tea.ts`: `variant`, `Cmd`/`Sub`, `run`
- [x] Program 1: counter < panel < app, plus a keyed list
- [x] Tests: equality, structuredClone, run end to end (mutation-checked)
- [x] Expected errors in `src/errors.ts`; elm-style comparison probe
- [x] README; tsc and tests clean; commit

## Decisions

- `variant<Msg>()(template)`, not the brief's `variant<"Step", number>()`:
  types are erased, so the tag must be a value; taking `Msg` checks the tag
  against the user's own union and infers the value type.
- A constructor returns the whole `Msg`, not the narrowed variant: the
  narrowed form made `program` infer `Msg` from `init` and reject `update`.
- Brand `Ctor` with a type-only unique symbol, so a closure with a
  hand-attached `into` is also rejected (X2).
- Leaves are the adapter's request itself (as first-order), and a leaf's
  message is its reply, so `map` is the only routing primitive.
- Subscription identity is request plus route; no fan-out sharing.
- Elm-style errors regenerated under this spike's TS 5.9.3 by copying its
  `src/` into `trash/` (not importing), so all three columns share a compiler.

## Open Questions

- Should equal requests on different routes share one source (Elm-style) or
  not (here)? A spec choice, independent of this design.
- Is a required runtime brand on every node worth closing H1 (forged node
  literals type-check)? All three designs have the hole.

## Final report

`pnpm exec tsc --noEmit` clean; `pnpm test` 9 pass. Answer: the hybrid works;
types are Elm-style's (about 29 lines, non-recursive), values are data
(structuredClone and deepStrictEqual with inline constructors), errors equal
Elm-style's and beat first-order's on a misspelt tag. Costs: the `{..., value}`
envelope is now the core's, and mappers cannot compute. Deviation: the
helper's spelling (see Decisions). All findings, quotes and the reproducing
commands: `spikes/constructor-tags/README.md`; mistakes in
`spikes/constructor-tags/src/errors.ts`; comparison probe in
`spikes/constructor-tags/probes/elm-compare.ts`.
