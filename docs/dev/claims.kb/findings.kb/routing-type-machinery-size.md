---
label: ROUTING_TYPE_SIZE
standing: bare
verify: >-
  for s in first-order-types elm-style-types constructor-tags; do
  (cd spikes/$s && pnpm install && pnpm exec tsc --noEmit && pnpm test) || exit; done;
  wc -l spikes/first-order-types/src/tea.ts
---

# How many lines of types each reply-routing design needs in TypeScript

In TypeScript, the first-order design needs about 128 lines of types,
one of them recursive; Elm-style needs about 22 and the constructor tag
about 29, neither recursive.

Line counts of the core's types, counted by the spikes the same way
(beyond the spec's four Addendum A.1 function types):

| Design | Lines of types | Recursive? |
|---|---|---|
| first-order (`tag`, `wrap`) | 128, including trivial data constructors | yes |
| Elm-style | about 22 | no |
| constructor tag | about 29 | no |

The reason is structural. A string tag must change the command's type at
each level, to record the route, so any type that needs the leaves (the
check that every handler is present, T2) has to unwrap every level. A
function route, or a constructor tag, leaves the leaf type untouched, and
depth is invisible to the types.

All three infer exactly, with no annotation beyond the model and message
types, through two levels of nesting and a `batch`. TypeScript 5.9.3 for
first-order and constructor tag, 7.0.2 for Elm-style.

The first-order count is the whole of `src/tea.ts`. The other two are
hand counts from each README's table.

Evidence: [first-order surface][fo], [Elm-style type machinery][elm],
[constructor tags, lines of types][ct].

[fo]: ../../../../spikes/first-order-types/README.md#surface
[elm]: ../../../../spikes/elm-style-types/README.md#type-machinery-t2-t3
[ct]: ../../../../spikes/constructor-tags/README.md#answers-to-the-brief
