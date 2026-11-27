---
label: CORE_NODE_NAMESPACE_PREFIX
standing: open
why:
  - ../../findings.kb/core-node-names-collide.md
---

# The core's node types carry a reserved prefix

The core's nodes are told apart by `type`, as leaves are, but with names
that no adapter may use: `tea/none`, `tea/batch` and `tea/tag`. The
prefix `tea/` is reserved to the core; an adapter's own types follow the
convention the spec's examples already use (`random/int`).

What it keeps:

- One discriminant for everything, `type`, so a handler table keyed by
  `type` stays the only lookup.
- A leaf is still the adapter's plain request.

What it costs:

- A convention, not a guarantee: an adapter that names a leaf `tea/batch`
  is misread exactly as `batch` is today. Nothing in the types stops it
  unless the leaf `type` is typed to exclude the prefix.
- Longer node names in every logged or compared command.

What it would change in `SPEC.md` if chosen:

- F6: "The core's own node types are `tea/none`, `tea/batch` and
  `tea/tag`; the prefix `tea/` is reserved to the core."
