---
managed-by: Skill(llm-subtask)
status: open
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

## Decisions

## Open Questions

## Final report
