---
label: FAILURE_POLICY_STALE_CONTINUE
standing: open
why:
  - ../../findings.kb/throw-leaves-loop-stale.md
  - ../../findings.kb/sync-drain-swallows-update-bugs.md
  - ../../findings.kb/prior-art-failure-policies.md
---

# A throw goes to whoever called `dispatch`, and the instance carries on

The core adds nothing: an exception from `update`, a handler or a source
propagates to the caller of `dispatch`, which is often an adapter. The
instance stays alive. This is what the TypeScript loop does with no policy
written, and what Hyperapp does ([prior art][pa]), so it is the baseline
the other two are measured against.

What it keeps:

- No code, and no stopping. A long-running application is not ended by
  one bad message, and a later `dispatch` carries on.
- The caller of `dispatch` sees the exception where it started, when that
  caller is the application itself.

What it costs:

- The state after a throw in `update` is stale, not clean: the model keeps
  its last good value, subscriptions are not reconciled, `render` is not
  called, and the messages behind the bad one wait until some unrelated
  `dispatch` ([stale][stale]).
- The exception usually lands in adapter code, because a synchronous drain
  runs `update` inside the stack of the handler that replied. The common
  `.then(reply).catch(fallback)` idiom swallows it, and the bug disappears
  with the model unchanged ([swallowed][swallow]).
- An Effect handler that throws never reports at all, so the flavor needs
  a defect observer either way ([defects][defects]).
- In Python an exception inside an asyncio task is reported only when
  the task is garbage-collected.

What it would change in `SPEC.md` if chosen:

- D3, resolved: "A throw propagates to the caller of `dispatch`. The
  instance stays alive; messages queued behind the failing one wait for
  the next `dispatch`."
- F8: say that a throw ends the current drain without reconciling or
  rendering.

[stale]: ../../findings.kb/throw-leaves-loop-stale.md
[swallow]: ../../findings.kb/sync-drain-swallows-update-bugs.md
[defects]: ../../findings.kb/effect-defects-swallowed.md
[pa]: ../../findings.kb/prior-art-failure-policies.md
