---
label: CHILD_ROUTING_DECLARATION_ADAPTER
standing: agent
why:
  - ../../findings.kb/declared-children-port.md
  - ../../findings.kb/declared-children-over-constructor-tags.md
  - ../../findings.kb/core-line-counts.md
  - ../../findings.kb/effect-tea-routing-is-wrap.md
  - ../../findings.kb/effect-tea-size-breakdown.md
---

# An optional module writes the routes from a declaration

The parent names its children once, and the module derives the parent's
message union and writes every route:
`parent<Own, OwnMsg>()({Left: counter, Right: counter})({init, ...})`
in TypeScript, with `byId(program, own => ids)` for keyed children, which
start and drop as the parent's own state lists them. In Python the
declaration is per child, by the message class that routes it:
`child(Counter, counter)`, `by_id(Row, counter, row_ids)`. The parent's
model keeps its children visible and writable in `update`, as
`{own, children}` in TypeScript and `Kept[Own]` in Python, so a reset is
an assignment. The module is built only on the core's public API, over
constructor tags.

> [!DRAFT] agent-authored 2026-11-27, vetoable: the front-runner.

What it keeps:

- The core's size: the module is outside the core, and uses only the
  public API, as P3 requires ([counts][counts]).
- The routes it writes equal the hand-written ones, so tests and the
  wire format are unchanged, over `wrap` and over constructor tags, and
  after `structuredClone` or pickling ([port][port], [tags][tags]).
- One-line errors: a misspelt child in a dispatched message or a model
  read, in both languages. First-order's nine-level tag error cannot
  occur, because no parent writes a tag.
- Child state stays visible, so F11 holds. None of effect-tea's events,
  outputs or `tell` are needed.

What it costs:

- A second way to compose, and a module to maintain: 145 non-blank,
  non-comment lines in TypeScript and 120 in Python, which is half to two
  thirds of a core.
- The parent's model shape is dictated: `{own, children}` or `Kept[Own]`.
- The module must drop `none` from its batches and unwrap a batch of one,
  or its routes differ from a hand-written parent's, because the core's
  `batch` does not normalize (the question in the decision).
- An own message equal to a child's is refused only in TypeScript, by a
  one-line error that does not say "clash". Python's types cannot refuse
  it: the child wins at runtime and the parent's own `update` never sees
  the message. Reading a child the parent does not have raises
  `KeyError` at runtime in Python.
- Over constructor tags a route is a constructor made per child; it was
  not tried over the Elm-style mapper, where a route is a function.
- A reset by assignment drops the child's own `init` command.

What it would change in `SPEC.md` if chosen:

- F6: add "A declared-children module, built on the public API, writes
  the routes for a parent that names its children." The core's primitive
  is unchanged.
- Packaging: list the module beside the adapters, under P3.

[port]: ../../findings.kb/declared-children-port.md
[tags]: ../../findings.kb/declared-children-over-constructor-tags.md
[counts]: ../../findings.kb/core-line-counts.md
