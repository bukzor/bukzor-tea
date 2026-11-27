---
label: NODE_BRAND_REQUIRED
standing: open
why:
  - ../../findings.kb/forged-node-literals.md
  - ../../findings.kb/python-forged-batch-node.md
---

# Every node carries a required marker

Every command and subscription node the core makes, including a leaf
lifted by `cmd()` or `sub()`, carries a marker property that is required
in its type and present at runtime. A hand-written object without it is
a type error where a command is expected.

What it keeps:

- T2 cannot be bypassed by a forged literal that merely has the right
  shape: the checker sees a missing marker.
- The type and the runtime value agree about what a command is.

What it costs:

- A marker value on every runtime node, which does not exist today. In
  the first-order design a leaf is the adapter's own request object, and
  it would no longer be: lifting it adds the marker.
- Not measured: whether the marker survives `structuredClone` (a
  symbol-keyed property would not, which is argued from how structured
  clone treats symbols; the spikes' clone check does not cover it), and
  what it does to a test that compares a command to a literal. A marker
  that is plain data (a string field) survives both and widens the data a
  handler sees.
- It stops accidental forgery only. Anyone can copy the marker.
- In Python the cheap closure found is private node classes, a
  convention and not a marker the checker sees. A required marker in
  Python is not built.

What it would change in `SPEC.md` if chosen:

- T2: add "A command or subscription that was not made by the core's
  constructors is a type error."
- Addendum A.1 and A.2: an adapter lifts its leaf with `cmd()` or `sub()`
  (already so in the first-order spike); the sketches show it.
