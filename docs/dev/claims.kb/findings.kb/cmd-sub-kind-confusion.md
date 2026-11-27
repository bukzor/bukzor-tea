---
label: CMD_SUB_CONFUSION
standing: bare
verify: |
  probe() {
    (cd spikes/$1 && pnpm install --silent && mkdir -p trash/probe &&
      printf '%s\n' "$2" > trash/probe/p.ts &&
      printf '%s\n' '{"extends":"../../tsconfig.json","include":["p.ts"]}' > trash/probe/tsconfig.json &&
      pnpm exec tsc --noEmit -p trash/probe/tsconfig.json)
  }
  for s in first-order-types constructor-tags; do
    (cd spikes/$s && pnpm install --silent && pnpm exec tsc --noEmit) || exit
  done
  grep -q 'tag("Key", keydown())' spikes/first-order-types/src/errors.ts || exit
  grep -q 'Sub.map(C.KeyPressed, keyboard.keydown())' spikes/constructor-tags/src/errors.ts || exit
  probe elm-style-types 'import type { Cmd, Sub } from "../../src/tea.ts";
  declare const s: Sub<number>;
  declare const c: Cmd<number>;
  // @ts-expect-error a subscription is not a command
  export const a: Cmd<number> = s;
  // @ts-expect-error a command is not a subscription
  export const b: Sub<number> = c;' || exit
  (cd spikes/python-types && uv sync -q && uv run pyright)
---

# Passing a subscription where a command belongs is a type error

In all three TypeScript designs and in Python, a subscription returned
where a command is expected is rejected, and the other way round.

- First-order and constructor tag: each has a compiled test line
  that returns a subscription from `update`, with the mismatch of the
  two kinds as its expected error.
- Elm-style: the command and subscription types each carry a brand that
  forbids the other's. This was a real hole before the brands were made
  mutually exclusive: a command was accepted where a subscription was
  expected, and its source went unrequired, which defeats T2. The spike
  found and fixed it; the check above is the fixed state, forward and
  backward.
- Python: `Cmd` and `Sub` are separate classes, so a bare `Keydown()`
  is not a `Cmd`, and pyright rejects returning it as one (a test in the
  spike's type checks).

The Elm-style message for this mistake is long, six lines that show the
brand symbols, because the node's internals leak into it. It lands on
the line that is wrong, which is what the finding on
[error texts][errors] measures.

Evidence: [first-order answers][fo], [Elm-style, weaker spots][es],
[Python, routing mistakes][py].

[errors]: routing-error-texts.md
[fo]: ../../../../spikes/first-order-types/README.md#first-order-types
[es]: ../../../../spikes/elm-style-types/README.md#type-machinery-t2-t3
[py]: ../../../../spikes/python-types/README.md#per-shape-t1-t2-t3-pyright-11414-strict-python-313
