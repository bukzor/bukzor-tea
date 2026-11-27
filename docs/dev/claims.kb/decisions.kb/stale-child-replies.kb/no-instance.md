---
label: STALE_CHILD_REPLIES_NO_INSTANCE
standing: open
why:
  - ../../findings.kb/declared-children-port.md
  - ../../findings.kb/keyed-child-reused-id-late-reply.md
  - ../../findings.kb/effect-tea-instance-numbers.md
---

# Ids are not reused, and a message for a missing id is ignored

The envelope stays `{type, id, value}`. A message for an id that is not
in the model returns the model unchanged, which the port tests. A parent
that never reuses an id has no stale replies to guard against.

What it keeps:

- The smallest envelope and the smallest model: no counter, no extra
  field.
- It is the port as built, and both integrated cores as built.

What it costs:

- A rule that the types do not enforce. An id that is removed and then
  added again receives the old child's late reply: measured in
  TypeScript, where the new row's `step` becomes the old row's reply
  ([reuse][reuse]). effect-tea's tutorial gives the same advice, never
  reuse ids, and for the same reason.
- Under identity by request and route, a row removed and added again
  within one drain keeps its old source, because reconcile sees an
  unchanged subscription. A row that owns a device would then never be
  told `ready` by a new source. Argued, not tested.
- A parent that must reuse ids, such as a list keyed by a user's name,
  has no protection.

What it would change in `SPEC.md` if chosen:

- F6: add "A keyed child's id is not reused while a reply to it can
  still be in flight."

[reuse]: ../../findings.kb/keyed-child-reused-id-late-reply.md
