---
label: CTOR_TAG_COMMAND_DATA
standing: bare
verify: cd spikes/constructor-tags && pnpm install && pnpm exec tsc --noEmit && pnpm test
---

# What a constructor-tag command is at runtime

Under the constructor-tag design, a command tree is plain data that
survives `structuredClone` and compares equal by deep equality, with no
naming discipline. The command that `update` returns two levels down is

```
{$: "map", into: {type: "Panel"},
 of: {$: "map", into: {type: "Counter"},
  of: {$: "map", into: {type: "Step"},
   of: {type: "random/int", min: 1, max: 10}}}}
```

- `structuredClone` of the command tree, and of the subscription tree,
  deep-equals the original.
- A command built with constructors made inline, on the spot, deep-equals
  one built with the exported constructors. Unlike Elm-style, nothing has
  to be named or module-level for equality to hold.
- The types reject a plain arrow function, and an arrow with a
  hand-attached template, as a route: only the core's `variant` makes a
  constructor.

Storing the function instead of its template fails 6 of the 9 tests,
including the `structuredClone` one.

One hole remains, shared with both other designs: a hand-written node
literal, such as `{$: "map", into: {type: "Nope"}, of: {type: "x"}}`,
type-checks as a command.

Evidence: the README's answers on whether the value is data and whether
the types reject a closure, under [answers to the brief][answers].

[answers]: ../../../../spikes/constructor-tags/README.md#answers-to-the-brief
