---
label: CHILD_ROUTING_DECLARATION_HAND
standing: open
why:
  - ../../findings.kb/tag-loses-child-id.md
  - ../../findings.kb/declared-children-port.md
---

# The parent writes each route itself

A parent embeds a child by wrapping the child's commands and
subscriptions with the core's routing function in `update` and
`subscriptions`, and by handling the wrapped message. This is F6 as
written. A list of children uses the template form of routing, which
carries the child's id ([why][id]).

What it keeps:

- Nothing beyond the core: no second way to compose, nothing to learn.
- Full control of the parent's model shape and of what a child message
  does in `update`.

What it costs:

- Boilerplate for every child, in two places: the command and the
  subscription. The spike's README sets one declaration against the same
  parent written by hand, about fifteen lines ([port][port]).
- Under the first-order candidate of reply routing, a wrong or missing
  route is the design's worst error, reported nine levels deep.
- Nothing helps with late replies to a removed child.

What it would change in `SPEC.md` if chosen:

- Nothing. F6 stands as it is, as worded under the chosen reply routing.

[id]: ../../findings.kb/tag-loses-child-id.md
[port]: ../../findings.kb/declared-children-port.md
