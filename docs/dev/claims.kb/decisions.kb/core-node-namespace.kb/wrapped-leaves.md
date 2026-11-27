---
label: CORE_NODE_NAMESPACE_WRAPPED
standing: open
why:
  - ../../findings.kb/core-node-names-collide.md
---

# The core wraps each leaf, so no request can look like a node

When an adapter's leaf becomes a command, the core puts it inside a node
of its own, `{kind: "leaf", req: <the request>}`. The core's own node
names live in `kind`, and a request is only ever the value of `req`, so
nothing a user writes in a request can be read as a node. The handler is
handed the request, unwrapped. The Elm-style spike's nodes are shaped
this way, for its own reason (the leaf holds a mapper beside the
request).

What it keeps:

- No reserved name of any kind: no string, no prefix, no field.
- A collision is impossible by construction, not by convention.

What it costs:

- The leaf is no longer the adapter's plain request. A test that
  compares a command to a literal must spell the wrapper, unless it uses
  the constructors, which the acceptance programs already do.
- One more level in every command and subscription tree.
- Untested for collisions: the Elm-style spike has the shape but no test
  with a request named like a core node.

What it would change in `SPEC.md` if chosen:

- F6 and Addendum A.1: the core's nodes are `none`, `batch`, routing and
  `leaf`; a leaf command is the value inside a `leaf` node, and a handler
  receives that value.
