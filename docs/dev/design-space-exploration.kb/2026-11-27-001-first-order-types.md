---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - ./CLAUDE.md
  - ../SPEC.md
  - ../design-space-exploration.md
---

# `first-order-types`: can the first-order design be typed readably?

**Parent:** <https:../design-space-exploration.md> (wave 1)

## Problem Statement

The spec's decision D1 has a "first-order" branch: commands and subscriptions
are pure data, and a reply finds its way back to a message without any
function stored in the command. The plan's hypotheses 2, 3 and 4 guess how:
one `tag(k, cmd)` wrapper for all routing, a phantom-typed command descriptor
so `update` knows each reply's type, and a recursive type that derives the
required handler set (T2). Nobody has compiled any of it. The worry is that it
works at runtime but the types either fail to infer (T3) or produce errors
nobody can read, which would sink the branch on ergonomics.

Find out. Write the types-only surface (`none`, `batch`, `tag` or whatever
you find works better, for commands and for subscriptions, plus the signature
of `run`) and acceptance program 1 against it: a counter driven by keydown,
nested two levels deep, where the innermost counter also issues one command
with a reply (invent a trivial one, such as "get a random step size"). The
runtime body of `run` may be `declare`d; this unit is about the type level.

Questions to settle and report:

- Does `update` type-check with no annotations beyond the model and message
  types? Where did you need one, and why?
- Is a missing handler or source a compile error at `run`, when the handler
  set is combined from two "adapters" (F10)? Quote the error.
- What does the error look like when the parent forgets to handle a child
  message, or wraps with the wrong tag? Quote it.
- Is the `{type, value}` envelope tolerable in the program text, or does it
  force awkward message types? Did you find a better primitive than `tag`?
- Does hypothesis 4 hold: is a phantom-typed descriptor really needed, or can
  the reply type come from somewhere else?
- Do values built this way stay comparable by plain deep equality (Q2)? Show
  one such test of `update`.

If the hypothesized design fails, say so plainly and spend the remaining time
on the nearest design that works, still with no function in any command.

**Scope (only these files):** `spikes/first-order-types/`, this file.

## Steps

- [x] Package scaffold (pnpm, strict tsconfig, typescript only)
- [x] Core type surface: `none`, `batch`, `tag`, `leaf`, `Handlers`, `run`
- [x] Two adapters (keyboard source, random handler)
- [x] Acceptance program 1: counter nested two levels, one reply command
- [x] Error cases with `@ts-expect-error`, messages captured
- [x] Deep-equality test of `update` (`node:test`)
- [x] Hypothesis 4 alternative (reply type from a registry)
- [x] README, final report, commit

## Decisions

- `Cmd<M, L>` / `Sub<M, L>` are opaque phantom interfaces (message type,
  leaf set, kind); the runtime values are plain `{$, into, of}` trees. The
  opaque names keep error text short (E1, E6).
- One `tag`/`wrap`/`batch`/`none` for both commands and subscriptions; a kind
  phantom keeps them apart, so no overloads (which give worse errors).
- `wrap(template, n)` added as the general primitive; `tag` is its shorthand.
  Reason: a keyed child list needs an id beside `value`.
- `wrap(_, none)` returns `none`, so Q2 tests need not spell out no-op paths.
- `program<Model, Msg>()` curried helper: the only way found to infer the leaf
  set without annotating it (E7).
- `node:test`, not vitest: zero extra dependencies, Node 22 strips types.

## Open Questions

- Is the `{}`-passes-as-`Cmd` hole (weak phantom type) worth a required brand
  property on every runtime value?
- Two adapters claiming the same leaf `type`: untested under either carrier.
- Is `exactOptionalPropertyTypes` worth its misleading hint in errors?

## Final report

`pnpm exec tsc --noEmit` clean; `pnpm test` 4/4 pass. Findings, quoted errors
and reproduce command: `spikes/first-order-types/README.md`. Hypotheses 2, 3
held; 4 held reduced (the leaf is itself the typed command). Against the brief:
`tag` alone is insufficient (needs `wrap`), and T3 holds only with a
`program()` helper. Deviations: added `wrap`, `cmd`/`sub`, `program`; a second
carrier (`src/registry/`) was built to test hypothesis 4. Runtime of `run` left
declared, as allowed.
