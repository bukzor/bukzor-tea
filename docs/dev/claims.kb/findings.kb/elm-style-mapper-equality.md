---
label: ELM_MAPPER_EQUALITY
standing: bare
verify: cd spikes/elm-style-types && pnpm install && pnpm exec tsc --noEmit && pnpm test
---

# When Elm-style commands compare equal in tests

Elm-style commands pass the spec's plain-equality test (Q2) only when
`map` stores its function as a node and every mapper is a named,
module-level function. Breaking either condition fails the test:

- The test of two levels of nesting fails when `map` composes a new
  closure instead of storing a node.
- An inline
  `step => ({type: "GotStep", step})` behaves identically and makes the
  command unequal to an otherwise identical one. So does a mapper that
  closes over the model.

With both, `deepEqual` on `update`'s output passes, and routing to the
wrong child (`Right` for `Left`) fails it. Nothing in the types enforces
the second condition; it is a discipline.

An equality that ignored functions would make every route equal, and
would pass exactly the bug that routing tests exist to catch.

This refutes the plan's hypothesis 1 on its Q2 leg: Q2 does not exclude
Elm-style.

Evidence: [Q2: how close to plain equality][q2].

[q2]: ../../../../spikes/elm-style-types/README.md#q2-how-close-to-plain-equality
