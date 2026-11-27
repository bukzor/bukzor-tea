---
label: LATE_REPLY_GUARDS
standing: bare
verify: >-
  (cd spikes/runtime-loop && pnpm install && node --test) &&
  (cd spikes/effect-flavor && pnpm install && pnpm test) &&
  (cd spikes/worker-split && pnpm install && pnpm test) &&
  (cd spikes/python-loop && uv sync && uv run pytest -q)
---

# Which replies the core has to drop, and what it needs to drop them

Every loop the spikes built, in both languages, had to drop the same
four kinds of reply, and the spec's F9 names none of them:

- a second reply to the same command, so that a handler replies at most
  once;
- a reply from a source whose subscription has stopped;
- any reply or dispatch after `stop`;
- a reply to a command that was cancelled.

The core cannot leave this to adapters. A plain handler that ignores its
cancel still replies, and a handler or source may reply synchronously,
before the core holds its cancel function (an Effect `Stream.make(1,2,3)`
replies three times before the source returns). The TypeScript loop
needs four pieces of state to drop them: a set of cancel functions, a
`done` flag per command, an `on` flag per source, and a `stopped` flag
per instance. The Python port needs the same four.

A command that never replies keeps its entry until `stop`; nothing else
signals that it is finished. A split adapter has the same leak on both
sides of the boundary.

Evidence: [lifecycle][rl], [reply after cancel][ef], [leaks][ws],
[Python bookkeeping][py].

[rl]: ../../../../spikes/runtime-loop/README.md#answers
[ef]: ../../../../spikes/effect-flavor/README.md#answers
[ws]: ../../../../spikes/worker-split/README.md#leaks-when-a-reply-never-comes
[py]: ../../../../spikes/python-loop/README.md#cancel-stop-and-the-handle
