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

Python has the hole too, in a different place. A bare leaf class is not a
command, but the core's own node classes are public and untyped inside, so
a hand-built `Batch((Keydown(),))` passes as any command, skips T2, and
fails only at runtime, with a `LookupError`
([the Python finding][pyfnd]). Its cheap closure is that `Batch` and `Into`
become private, so that only `batch`, `into` and `NONE` make nodes: a
convention, as `Handlers({})` is, and not a marker the checker enforces.
The question does not wait on the routing decision, since all three
answers share the hole.

| | [Required brand][req] | [Optional brand][opt] |
|---|---|---|
| A hand-written node is rejected | yes | no |
| A marker value on every runtime node | yes | no |
| A leaf is the adapter's plain request | no, it carries the marker | yes |
| Deep equality and clone, with the marker | not measured | unchanged |
| Closes T2's bypass | for accidents, not for copying the marker | no |
| In Python | private node classes: a convention, not a checked marker | a hand-built `Batch` passes |

Nobody has measured what the marker costs: what it does to the shape of a
leaf, to `structuredClone` (a symbol-keyed marker is not copied), to
tests that compare a command against a literal, or to the size of the
core. The integrated cores took the optional brand and measured nothing
about the marker. The consequence of the hole is narrow, since a forged node needs a
hand that bypasses the constructors, so the evidence that would produce a
recommendation is that measurement: build the marker in one spike and
run the equality, clone and size checks against it.

No recommendation.

## Ruling

[fnd]: ../findings.kb/forged-node-literals.md
[pyfnd]: ../findings.kb/python-forged-batch-node.md
[req]: node-brand.kb/required-brand.md
[opt]: node-brand.kb/optional-brand.md
