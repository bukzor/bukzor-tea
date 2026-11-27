---
label: NODE_BRAND
standing: open
why:
  - ../python-implementation.md
---

# Should a command or subscription carry a required marker, so a hand-written one is rejected?

Not a clause of the spec; the spikes raised it. In every TypeScript
design a hand-written object type-checks as a command, because the types
ride on optional properties that do not exist at runtime ([the
finding][fnd]). Such a forged node skips T2, since its request adds
nothing to the handlers `run` requires. The question is whether to close
that, and the only way found is a required marker on every node, at
runtime as well as in the type.

Python does not have the hole: its `Cmd` is nominal, so the question is
for TypeScript only. It does not wait on the routing decision, since all
three answers share the hole.

| | [Required brand][req] | [Optional brand][opt] |
|---|---|---|
| A hand-written node is rejected | yes | no |
| A marker value on every runtime node | yes | no |
| A leaf is the adapter's plain request | no, it carries the marker | yes |
| Deep equality and clone, with the marker | not measured | unchanged |
| Closes T2's bypass | for accidents, not for copying the marker | no |

Nobody has measured what the marker costs: what it does to the shape of a
leaf, to `structuredClone` (a symbol-keyed marker is not copied), to
tests that compare a command against a literal, or to the size of the
core. The consequence of the hole is narrow, since a forged node needs a
hand that bypasses the constructors, so the evidence that would produce a
recommendation is that measurement: build the marker in one spike and
run the equality, clone and size checks against it.

No recommendation.

## Ruling

[fnd]: ../findings.kb/forged-node-literals.md
[req]: node-brand.kb/required-brand.md
[opt]: node-brand.kb/optional-brand.md
