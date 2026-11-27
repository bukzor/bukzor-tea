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
| A late reply to a removed id that was added again | refused | applied to the new child (measured in TypeScript) |
| A row removed and added again within one drain | a new source, if the instance is in the route | keeps the old source, so a device-owning row never gets `ready` (argued) |
| Added to the envelope | one field, `instance` | nothing |
| Added to the parent's model | a counter | nothing |
| Built and tested | effect-tea read only; no spike built it | the removed-id case in the port and in both integrated cores; the reuse hazard in the integrated TypeScript core |

The first row of the table is tested. The second row is measured for
no-instance in TypeScript ([the reuse test][reuse]); the integrated Python
core never reuses an id, so it does not exercise it. The instance field's
column is how effect-tea works and how the spikes expect it would; no
spike built it. The third row is argued from how reconcile compares a
subscription's identity, which is its request and route, and was not
tested.

No recommendation. The hazard that the instance field fixes is
measured; the fix is not built. The evidence that would produce a
recommendation is the counter built into the declared layer, with a test
of the reuse case and of the within-one-drain case, and a measure of what
it adds to a route's size. Related: the [late-reply guards][lrg] cover replies to commands the
core cancels, not replies to a child the parent removed.

## Ruling

[crd]: child-routing-declaration.md
[inst]: stale-child-replies.kb/instance-field.md
[none]: stale-child-replies.kb/no-instance.md
[lrg]: ../findings.kb/late-reply-guards.md
[reuse]: ../findings.kb/keyed-child-reused-id-late-reply.md
