---
label: STALE_CHILD_REPLIES
standing: open
why:
  - child-routing-declaration.md
  - ../python-implementation.md
---

# What stops a removed child's late reply from reaching a new child with the same id?

A list of children is keyed by id. A child with id `"3"` starts a command
and is removed; later the parent adds a new child with id `"3"`. The old
command's reply arrives, carrying the id, and routes to the new child.
This comes from the declared-routing spike, which found that effect-tea
fixes it and that the port does not. The decision waits on
[child routing][crd], because it is about what the envelope carries and
who counts starts.

- [Instance field][inst]: each start of a child gets a number, the number
  rides in the envelope, and `update` drops a reply whose number is not
  the current one.
- [No instance][none]: ids are not reused, and `update` ignores a message
  for an id that is no longer in the model.

| | Instance field | No instance |
|---|---|---|
| A late reply to a removed id | ignored | ignored |
| A late reply to a removed id that was added again | refused | applied to the new child |
| Added to the envelope | one field, `instance` | nothing |
| Added to the parent's model | a counter | nothing |
| Built and tested | effect-tea read only; not in the port | the port tests the removed-id case |

The first row of the table is tested in the port. The second row is how
effect-tea works and how the spike expects the port would; it was not
built.

No recommendation. The spike's note is that the counter is worth testing
if keyed children with reusable ids matter. The evidence that would produce one is a keyed list where ids are reused,
with the counter built into the declared layer and a test of the reuse
case. Related: the [late-reply guards][lrg] cover replies to commands the
core cancels, not replies to a child the parent removed.

## Ruling

[crd]: child-routing-declaration.md
[inst]: stale-child-replies.kb/instance-field.md
[none]: stale-child-replies.kb/no-instance.md
[lrg]: ../findings.kb/late-reply-guards.md
