---
label: REPLY_TYPE_CARRIER_LEAF_PHANTOM
standing: agent
why:
  - ../../findings.kb/reply-type-on-leaf.md
  - ../../findings.kb/python-reply-type-variance-hole.md
---

# The adapter declares the reply type on its leaf

An adapter's leaf type names its reply. In TypeScript,
`interface RandomInt extends Desc<number>`, and a `cmd(leaf)` lift gives
a `Cmd<number, RandomInt>`. The handler set derives its reply type from
the leaf: `Handlers<L>` is keyed by each leaf's `type`, and each entry is
`Handler<leaf, reply of leaf>`. In Python,
`class RandomInt(CmdLeaf[int, "RandomInt"])` makes the leaf value itself
a command that carries `int`.

> [!DRAFT] agent-authored 2026-11-27, vetoable: the front-runner.

What it keeps:

- One declaration per leaf, local to the adapter. No shared global
  interface.
- One type drives both what `update` sees and what the handler set
  requires, so the adapter cannot state two answers.
- It is the shape that exists in Python, where the leaf's class is the
  carrier ([Python layout][py]).

What it costs:

- Every leaf type extends the core's `Desc<R>`, and every adapter calls
  a lift, `cmd()` or `sub()`, at the point of construction.
- The reply type rides on an optional property that does not exist at
  runtime. That is the same weakness that lets a hand-written node pass
  as a command ([forged nodes][forged]).
- Two adapters that pick the same leaf `type` would merge their entries
  in the handler set's key. The spike did not check what then happens.
- In Python the reply type must be made invariant by a method on the leaf
  (`reply_witness`), or a handler with the wrong reply type is accepted
  ([variance][pyv]).

What it would change in `SPEC.md` if chosen:

- Addendum A.1: add `Desc<R>` as the adapter-facing carrier of a leaf's
  reply type, with `cmd()` and `sub()` to lift a leaf to a command or
  subscription. `Handler<C, R>` stays as it is, and `Handlers` derives
  `R` from the leaf.

[py]: ../../findings.kb/reply-type-on-leaf.md
[forged]: ../../findings.kb/forged-node-literals.md
[pyv]: ../../findings.kb/python-reply-type-variance-hole.md
