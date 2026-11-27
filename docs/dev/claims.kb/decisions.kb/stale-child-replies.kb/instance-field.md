---
label: STALE_CHILD_REPLIES_INSTANCE
standing: open
why:
  - ../../findings.kb/effect-tea-instance-numbers.md
  - ../../findings.kb/declared-children-port.md
---

# Each start of a child carries an instance number

Each time a keyed child starts, it takes the next number from a counter
in the parent's model. Every command and subscription the child issues
carries the number in its route, next to the id, so the reply does too.
`update` compares the reply's number with the one now at that id, and
drops the message if they differ. An id may be removed and added again.

What it keeps:

- A removed child's late reply is refused even when its id is back, which
  is how effect-tea handles it ([instances][inst]).
- Ids can be reused freely.
- A row removed and added again within one drain gets a new source,
  because the instance is part of its route and so of its identity
  (argued, not tested).

What it costs:

- A counter in the parent's model, and one more field in the envelope.
- A view event that names a child carries no instance unless the view
  forwards one; effect-tea's tutorial still advises never reusing ids for
  that reason.
- Not built or tested in any spike; the cost above is the spike's
  estimate.

What it would change in `SPEC.md` if chosen:

- The envelope of a keyed route gains an `instance` field, or the
  declared-children module owns it; F6 says so.

[inst]: ../../findings.kb/effect-tea-instance-numbers.md
