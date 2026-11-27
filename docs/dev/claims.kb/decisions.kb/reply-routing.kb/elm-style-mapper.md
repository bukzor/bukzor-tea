---
label: REPLY_ROUTING_ELM_MAPPER
standing: open
why:
  - ../../findings.kb/elm-style-mapper-equality.md
  - ../../findings.kb/routing-type-machinery-size.md
  - ../../findings.kb/worker-split-boundary.md
  - ../../findings.kb/python-route-equality-and-pickling.md
---

# The route is a function, composed by `map`

A command holds a function from its reply to a message, and
`map(f, cmd)` stores `f` beside the inner command. An adapter's command
constructor takes the reply function as its last argument:
`randomInt(min, max, GotStep)`. This is Elm's design.

What it keeps:

- The smallest types: about 22 lines, not recursive, exact inference at
  any depth ([type size][size]).
- A wrong mapper is reported on the argument that is wrong, an error
  only this design has.
- A route that computes: a reply can become one of several messages, and
  the message can have any payload field name.
- It runs split across a worker as well as the data designs do
  ([worker split][worker]).

What it costs:

- Test equality needs a discipline the types do not enforce: every
  mapper a named module-level function, and `map` storing a node rather
  than composing ([equality][eq]). An inline arrow is behaviorally
  identical and breaks equality.
- A command cannot be posted, cloned or logged as data. Only its leaf
  can. No requirement in the spec needs more, but replay across
  processes would.
- In Python the serialization cost shrinks to the cost of a lambda,
  because named functions pickle ([pickling][pickle]).

What it would change in `SPEC.md` if chosen:

- F3: "Outputs are inert. `update` returns descriptions it never
  performs; a description may hold pure functions that the runtime
  applies to replies."
- Acceptance test: "no function appears in any model or message, and
  none is called by the program."
- D2: identity is equality of the request part, and equal requests share
  one source (the spike measured this, with no keys).

[size]: ../../findings.kb/routing-type-machinery-size.md
[worker]: ../../findings.kb/worker-split-boundary.md
[eq]: ../../findings.kb/elm-style-mapper-equality.md
[pickle]: ../../findings.kb/python-route-equality-and-pickling.md
