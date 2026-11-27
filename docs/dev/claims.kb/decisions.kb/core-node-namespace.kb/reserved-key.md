---
label: CORE_NODE_NAMESPACE_KEY
standing: open
why:
  - ../../findings.kb/core-node-names-collide.md
---

# The core's nodes are marked by a field no request may have

The core's nodes carry a `$` field (`{$: "batch", of: [...]}`), and a
leaf is any object without one. The user's `type` strings are all free.
The first-order and constructor-tag spikes and the integrated TypeScript
core are built this way.

What it keeps:

- No user command name can collide, including the three that collide
  today.
- A leaf is still the adapter's plain request.

What it costs:

- A request that has a `$` field is misread as a node. The
  constructor-tag spike names this and did not test it, and neither did the integrated core.
- A reserved field name, instead of a reserved string, which is the same
  kind of convention. Nothing in the types stops an adapter from having
  the field unless the leaf type excludes it.

What it would change in `SPEC.md` if chosen:

- Addendum A.1: a leaf is an object with no `$` field.
- F6: the core's nodes carry a `$` field; the field name is reserved.
