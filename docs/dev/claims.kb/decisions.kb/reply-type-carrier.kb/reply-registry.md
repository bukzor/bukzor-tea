---
label: REPLY_TYPE_CARRIER_REGISTRY
standing: open
why:
  - ../../findings.kb/reply-type-on-leaf.md
---

# Adapters register each leaf's reply type in one shared interface

The core exports an empty interface, `Replies`. Each adapter adds its
leaf's reply type to it by declaration merging:
`declare module "..." { interface Replies { "random/int": number } }`.
A command lifted from a request with `type: "random/int"` then has the
reply `Replies["random/int"]`. The request stays a plain
`{type, ...}` object.

What it keeps:

- The request object has no phantom and no base type to extend.
- It works for what `update` sees: a wrong reply type is rejected by
  a compiled expected-error check in the spike ([finding][f]).

What it costs:

- A global type namespace. Every adapter in a program writes into the
  same interface, so the reply type of `"random/int"` is whatever the
  last-loaded declaration says. This is argued, not measured by the
  spike.
- A second place to keep in step with the handler: the registry entry
  and the handler's own type are two statements of one fact.
- Untested for T2. The spike's registry commands carry only the message
  type, with no leaf set, so a handler-set requirement derived from the
  registry was not built.
- Not available in Python. Python has no declaration merging, and the
  Python spike carries the type on the leaf's class.
- Argued, then checked once while writing this entry (a probe against
  the spike's registry, not a spike result): two adapters declaring
  different reply types for one `type` string is a compile error
  ("Subsequent property declarations must have the same type"), not a
  silent collision. Two adapters declaring the same reply type merge
  without complaint, and their handler sets still collide at runtime as
  they would under the phantom. So the earlier claim that the registry
  collides silently holds only for equal types.

What it would change in `SPEC.md` if chosen:

- Addendum A.1: add the `Replies` interface and a rule that every
  adapter registers each leaf's reply type in it. `Handler<C, R>` stays
  as it is, and `Handlers` reads `R` from the registry by `type`.

[f]: ../../findings.kb/reply-type-on-leaf.md
