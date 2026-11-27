---
label: NODE_BRAND_OPTIONAL
standing: open
why:
  - ../../findings.kb/forged-node-literals.md
  - ../../findings.kb/python-forged-batch-node.md
---

# The brand stays optional and the hole is accepted

The types stay as the spikes built them: the type information rides on
optional properties, and a node written by hand is accepted as a
command. T2 holds for every value the core's constructors made, which is
every value in the acceptance programs.

What it keeps:

- A runtime value is exactly the data it says: no marker, a leaf is the
  adapter's plain request, and clone and deep equality are untouched.
- The smallest core. The spikes' line counts do not include a marker.

What it costs:

- A forged node, such as `{}` in the first-order design, type-checks as a
  command and bypasses T2. Nothing in the spikes does this by accident,
  but nothing stops it.
- In Python a hand-built `Batch` passes as any command and fails at
  runtime with a `LookupError`, which fail-stop turns into a stopped
  instance.
- The spec cannot claim T2 for every value; it claims it for the values
  the constructors make.

What it would change in `SPEC.md` if chosen:

- T2: add "T2 holds for commands and subscriptions made by the core's
  constructors; a value written by hand is not checked."
