---
label: STANDALONE_UPDATE_INFERENCE
standing: bare
verify: |
  for s in first-order-types elm-style-types constructor-tags; do
    (cd spikes/$s && pnpm install && pnpm exec tsc --noEmit) || exit
  done
  grep -q '^function update(msg: Counter.Msg' spikes/first-order-types/src/errors.ts
---

# What TypeScript infers for an `update` written on its own

An `update` function written as a standalone arrow, outside a
`program(...)` call, is inferred to return an array rather than a pair,
and in the first-order design it also loses the set of leaf commands it
emits. Written inside a `program(...)` call, the same function infers
exactly, with no annotation beyond the model and message types.

- The first-order spike has the failing case as a compiled test: the
  unannotated function is not assignable to the pair type the program
  requires, which `tsc` reports and the spike asserts with
  `@ts-expect-error`. Its `inferred.ts` then asserts the exact leaf set
  at every level of the nested counter.
- The Elm-style spike reports the same array-for-pair error in its README
  and fixes it the same way, by an identity helper that gives `update` a
  pair as its expected type. It has no test for the failing case, so that
  half is the spike's account only; the helper's success is asserted
  there too.
- The constructor-tag spike uses the same helper and infers exactly.

The helper is needed because a returned `[model, cmd]` literal is typed
as an array unless something tells the checker that a pair is expected.
That cause does not depend on how a route is represented, so it holds in
all three TypeScript designs. Python does not have it: a returned tuple
is already a tuple ([pyright][py]).

Evidence: [first-order, answers][fo], [Elm-style, type machinery][es].

[fo]: ../../../../spikes/first-order-types/README.md#first-order-types
[es]: ../../../../spikes/elm-style-types/README.md#type-machinery-t2-t3
[py]: pyright-strict-typing.md
