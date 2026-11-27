---
label: FORGED_NODE_LITERALS
standing: bare
verify: |
  probe() {
    (cd spikes/$1 && pnpm install --silent && mkdir -p trash/probe &&
      printf '%s\n' "$2" > trash/probe/p.ts &&
      printf '%s\n' '{"extends":"../../tsconfig.json","include":["p.ts"]}' > trash/probe/tsconfig.json &&
      pnpm exec tsc --noEmit -p trash/probe/tsconfig.json)
  }
  probe first-order-types 'import type { Cmd } from "../../src/tea.ts"; export const forged: Cmd<number, never> = {};' || exit
  probe elm-style-types 'import type { Cmd } from "../../src/tea.ts"; export const forged: Cmd<number> = { kind: "leaf", req: { type: "x" }, toMsg: (n: never) => n };' || exit
  (cd spikes/constructor-tags && pnpm install --silent && pnpm exec tsc --noEmit) || exit
  grep -q '^export const forged' spikes/constructor-tags/src/errors.ts
---

# A hand-written object type-checks as a command in all three TypeScript designs

In every TypeScript design a value written by hand, bypassing the
core's constructors, is accepted as a command. The type information
rides on optional properties that never exist at runtime, and TypeScript
accepts any object for a type whose members are all optional, so the
types cannot tell a real node from a forged one.

- First-order: the empty object `{}` is accepted as a `Cmd` of any
  message type. A descriptor missing its `cmd()` lift is rejected, but
  `{}` is not.
- Elm-style: the brands are optional, so a hand-built leaf node, with
  any request, is accepted as a command that needs no handler. The
  check above forges one whose request no adapter handles.
- Constructor tag: a hand-built map node whose template names a message
  that does not exist, `{$: "map", into: {type: "Nope"}, of: {type: "x"}}`,
  is accepted. The spike keeps it in `errors.ts` as a compiled
  line without an expected error. Only the constructor is unforgeable,
  not the node.

The consequence is narrow. A forged node skips the exhaustiveness check
of T2, since its request adds nothing to the set of handlers `run`
requires. Code that never forges one, which is all code written through
the core's constructors, is unaffected. Closing the hole takes a
required marker property on every node, which costs a runtime value
that does not exist today (see [node brand][nb]). The integrated Python
core has the same hole in its own node classes
([forged batch][pyb]).

Evidence: [first-order answers][fo], [constructor tags, forged node literals][ct],
[Elm-style, type machinery][es].

[nb]: ../decisions.kb/node-brand.md
[pyb]: python-forged-batch-node.md
[fo]: ../../../../spikes/first-order-types/README.md#first-order-types
[ct]: ../../../../spikes/constructor-tags/README.md#answers-to-the-brief
[es]: ../../../../spikes/elm-style-types/README.md#type-machinery-t2-t3
