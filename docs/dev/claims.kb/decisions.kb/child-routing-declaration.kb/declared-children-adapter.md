---
label: CHILD_ROUTING_DECLARATION_ADAPTER
standing: agent
why:
  - ../../findings.kb/declared-children-port.md
  - ../../findings.kb/effect-tea-routing-is-wrap.md
  - ../../findings.kb/effect-tea-size-breakdown.md
---

# An optional module writes the routes from a declaration

The parent names its children once, and the module derives the parent's
message union and writes every route:
`parent<Own, OwnMsg>()({Left: counter, Right: counter})({init, ...})`,
with `byId(program, own => ids)` for keyed children, which start and drop
as the parent's own state lists them. The parent's model is
`{own, children}`, both visible and writable in `update`, so a reset is a
plain assignment. The module is built only on the core's public API.

> [!DRAFT] agent-authored 2026-11-27, vetoable: the front-runner.

What it keeps:

- The core's size: the spike's layer is 139 lines, outside the core, and
  uses only the public API, as P3 requires.
- The routes it writes equal the hand-written ones, so tests and the
  wire format are unchanged ([port][port]).
- One-line errors: a misspelt child in a dispatched message or a model
  read. First-order's nine-level tag error cannot occur, because no
  parent writes a tag.
- Child state stays visible, so F11 holds. None of effect-tea's events,
  outputs or `tell` are needed.

What it costs:

- A second way to compose, and about 140 lines to maintain.
- The parent's model shape is dictated: `{own, children}`.
- An own message whose tag equals a child's name is accepted in the
  spike, and the child wins at runtime. effect-tea refuses it with a
  compile error (`NoClash`); the module should too, which was not built
  and adds type machinery whose size is not measured.
- Built over the first-order `wrap` only. Over the constructor tag a
  route is a constructor made per child; over the Elm-style mapper it is
  a function. Neither was tried.
- Not run under the real loop (the spike's `run` is declared only), and a
  reset by assignment drops the child's own `init` command.

What it would change in `SPEC.md` if chosen:

- F6: add "A declared-children module, built on the public API, writes
  the routes for a parent that names its children." The core's primitive
  is unchanged.
- Packaging: list the module beside the adapters, under P3.

[port]: ../../findings.kb/declared-children-port.md
