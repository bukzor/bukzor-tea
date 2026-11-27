---
label: CTOR_TAG_ENVELOPE
standing: bare
verify: cd spikes/constructor-tags && pnpm install && pnpm exec tsc --noEmit && pnpm test
---

# What shape a TypeScript constructor-tag design requires of a message

The TypeScript constructor-tag runtime builds a routed message as
`{...template, value: reply}`. So every message variant that a reply or a
child's message is routed into must carry its payload in a field named
`value`. Variants that are never routing targets are unconstrained.

- A keyed child is a template with one more field:
  `{type: "Counter", id: 1}` routes a child message to
  `{type: "Counter", id: 1, value: ...}`.
- Elm-style's free choice of payload name, `{type: "GotStep", step}`, is
  not expressible.
- The first-order design dictates the same `value` field, through
  `tag(k, cmd)` (`{type: k, value}`) and `wrap(template, cmd)`.

The user's message type stays an ordinary discriminated union, declared
first; each constructor is one line naming it,
`const Step = variant<Msg>()({type: "Step"})`. TypeScript erases types,
so the tag is passed as a value.

Python has no such rule: its core calls the constructor positionally
([positional call][pos]).

Evidence: [keyed children and declarations][keyed].

[pos]: python-constructor-positional-call.md
[keyed]: ../../../../spikes/constructor-tags/README.md#answers-to-the-brief
