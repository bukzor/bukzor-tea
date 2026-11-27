---
label: FAILURE_POLICY_FAIL_STOP
standing: agent
why:
  - ../../findings.kb/throw-leaves-loop-stale.md
  - ../../findings.kb/sync-drain-swallows-update-bugs.md
  - ../../findings.kb/fail-stop-cost.md
  - ../../findings.kb/effect-defects-swallowed.md
  - ../../findings.kb/python-context-manager-handle.md
  - ../../findings.kb/prior-art-failure-policies.md
---

# A throw stops the instance, and the error is re-raised where no adapter can swallow it

Any throw from `update`, a handler, a source, `observe` or `render` stops
the instance exactly as `stop` does: the queue is cleared, live sources
stop, in-flight commands are cancelled, and later replies and dispatches
are dropped. The error is recorded and re-raised, and it is raised again
when the program's handle is closed, so that an adapter's own `catch`
cannot hide it. In Python the handle is `with Loop(...) as h`, and the
exit is where the error resurfaces. In the Effect flavor, a defect inside
an Effect handler is rethrown from a fiber observer, so the plain and
Effect flavors agree.

> [!DRAFT] agent-authored 2026-11-27, vetoable: the front-runner.

What it keeps:

- A defined state after every failure. The model is its last good value,
  nothing is stranded, and no view or source describes a model that no
  longer exists ([stale after a throw][stale]).
- An error that cannot vanish into an adapter's `catch`
  ([swallowed][swallow]), which includes the Effect flavor's silent
  defect ([defects][defects]).
- A small implementation: 4 lines in the drain and 3 for the re-raise,
  and the same `except` clause covers every callback the drain runs
  ([cost][cost]).
- Agreement with effect-tea, whose documented rule is that a defect ends
  the run ([prior art][pa]).

What it costs:

- A program cannot survive a bug in `update`. Whoever wants a long-running
  application to carry on must restart the instance.
- Where the error surfaces is a choice not yet made for TypeScript. In
  Python it is the handle's exit, so an application waiting inside the
  `with` block learns of the bug only when the block ends
  ([handle][handle]). In TypeScript a rethrow through the replying
  adapter's stack is the thing that gets swallowed. The two ways out are a
  `queueMicrotask` rethrow, which keeps that call in the core for error
  reporting only (so it conflicts with
  [synchronous draining][sync] dropping it from F7), or a recorded error
  the handle exposes, as in Python. Neither was built in TypeScript.
- The TypeScript loop was never given this policy; its cost there is a
  prediction of about 3 lines. A throw from `observe` or `render` is
  covered by the same clause but untested.

What it would change in `SPEC.md` if chosen:

- D3, resolved: "A throw from `update`, a handler, a source, `observe` or
  `render` stops the instance, records the error, and re-raises it where
  an adapter cannot swallow it. A failure a handler expects is a reply it
  makes itself."
- F9: add that an instance stopped by an error is stopped as by `stop`,
  and that the handle reports the error.
- A.3: `fromEffect` and `fromStream` surface defects, as the spike's
  fiber observer does; the sentence "failures must become replies" stays.
- A.4: the row "Typed failures" for a plain application reads "a throw
  stops the program" in place of "by convention".

[stale]: ../../findings.kb/throw-leaves-loop-stale.md
[swallow]: ../../findings.kb/sync-drain-swallows-update-bugs.md
[defects]: ../../findings.kb/effect-defects-swallowed.md
[cost]: ../../findings.kb/fail-stop-cost.md
[pa]: ../../findings.kb/prior-art-failure-policies.md
[handle]: ../../findings.kb/python-context-manager-handle.md
[sync]: ../dispatch-synchrony.kb/sync-drain.md
