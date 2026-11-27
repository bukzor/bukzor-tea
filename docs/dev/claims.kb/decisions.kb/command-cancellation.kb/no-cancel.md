---
label: COMMAND_CANCELLATION_NO_CANCEL
standing: open
why:
  - ../../findings.kb/effect-tea-no-cancellation.md
  - ../../findings.kb/late-reply-guards.md
  - ../../findings.kb/handler-sync-reply-before-cancel.md
---

# Commands cannot be cancelled; every reply arrives and `update` decides

A handler is `(cmd, reply) => void`. Once started, a command runs to its
end and its reply reaches the core. `stop` ends the run: the core drops
every later reply and dispatch, but does not interrupt a command. Work
that should stop when the state changes is a subscription. This is
effect-tea's documented rule ([no cancel][et]), read from its guide; the
spikes built nothing like it.

What it keeps:

- A smaller core. No set of cancel functions, no cancel type on handlers,
  and the whole bug family of replies before the cancel function is
  assigned disappears ([sync reply][syncreply]).
- A command is atomic: no change of state cuts a save or a write in
  half, which is effect-tea's stated reason.
- Python needs no cancel return type for commands, so only the sources'
  `Cancel` remains.

What it costs:

- `stop` can no longer release a command's resources. A slow request or
  timer keeps running after `stop`, and its reply is dropped when it
  arrives. In the Effect flavor the fiber is not interrupted by `stop`.
- The late-reply guards stay: the `stopped` and `done` flags are still
  needed, and a reply that arrives after the state moved on goes to
  `update`, which must decide if it applies ([late replies][late]). Keyed
  children then need an instance counter to tell an old row's reply from a
  new row's ([instance numbers][inst]).
- A handler must be written to tolerate being cut off when the process
  ends, as effect-tea requires.

What it would change in `SPEC.md` if chosen:

- A.1: `Handler<C, R>` returns `void`; `Source` keeps its `Cancel`.
- F9: "`stop` tears down every live subscription. A command in flight when
  `stop` is called is not interrupted, and its reply is dropped."
- A.3: `fromEffect` returns no cancel; the Effect handler is not
  interrupted by `stop`. The A.4 row "Cleanup on stop" changes to say so.
- The amendment on late replies keeps its other clauses; the clause on a
  cancelled command's reply no longer applies.

[et]: ../../findings.kb/effect-tea-no-cancellation.md
[late]: ../../findings.kb/late-reply-guards.md
[syncreply]: ../../findings.kb/handler-sync-reply-before-cancel.md
[inst]: ../../findings.kb/effect-tea-instance-numbers.md
