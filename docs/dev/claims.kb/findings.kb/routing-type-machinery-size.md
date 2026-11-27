---
label: ROUTING_TYPE_SIZE
standing: bare
verify: >-
  for s in first-order-types elm-style-types constructor-tags; do
  (cd spikes/$s && pnpm install && pnpm exec tsc --noEmit && pnpm test) || exit; done;
  wc -l spikes/first-order-types/src/tea.ts
---

# How many lines of types each reply-routing design needs in TypeScript

In TypeScript, the three designs need about the same amount of type
machinery: about 31 lines for first-order, 22 for Elm-style and 29 for the
constructor tag. None is recursive.

Line counts of the core's types, counted by the spikes the same way
(beyond the spec's four Addendum A.1 function types):

| Design | Lines of types | Recursive? |
|---|---|---|
| first-order (`tag`, `wrap`) | about 31 | no |
| Elm-style | about 22 | no |
| constructor tag | about 29 | no |

All three carry the set of leaf commands as its own type parameter, which
routing never touches, so the check that every handler is present (T2)
reads it directly at any depth. They differ in the message parameter: a
string tag builds a new message type at each level, and a function route or
a constructor tag is checked against a message type the user already wrote.
That difference shows in the error texts, not in the size.

The first-order spike's whole `src/tea.ts` is 128 lines, but that file also
holds the data constructors, the Addendum A.1 types, `Program` and `run`.
The Elm-style spike predicted, without building it, that first-order would
need a recursive type to dig leaves out of wrappers. It does not.

All three infer exactly, with no annotation beyond the model and message
types, through two levels of nesting and a `batch`. TypeScript 5.9.3 for
first-order and constructor tag, 7.0.2 for Elm-style.

All three are hand counts. First-order: the four phantom symbols, `Desc`,
`ReplyOf`, `Node`, `Cmd`, `Sub`, `AnyNode`, three extractors, `Rebuild`,
`Handlers` and `Sources` in `src/tea.ts`. The other two are from each
README's table.

Evidence: [first-order surface][fo], [Elm-style type machinery][elm],
[constructor tags, lines of types][ct].

[fo]: ../../../../spikes/first-order-types/README.md#surface
[elm]: ../../../../spikes/elm-style-types/README.md#type-machinery-t2-t3
[ct]: ../../../../spikes/constructor-tags/README.md#answers-to-the-brief
