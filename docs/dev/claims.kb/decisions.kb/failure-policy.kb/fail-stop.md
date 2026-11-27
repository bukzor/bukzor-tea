---
label: FAILURE_POLICY_FAIL_STOP
standing: agent
why:
  - ../../findings.kb/throw-leaves-loop-stale.md
  - ../../findings.kb/sync-drain-swallows-update-bugs.md
  - ../../findings.kb/fail-stop-cost.md
  - ../../findings.kb/fail-stop-surfacing.md
  - ../../findings.kb/effect-defects-swallowed.md
  - ../../findings.kb/python-context-manager-handle.md
  - ../../findings.kb/prior-art-failure-policies.md
---

# A throw stops the instance, and the handle reports the error where no adapter can swallow it

Any throw from `update`, a handler, a source, `observe` or `render` stops
the instance exactly as `stop` does: the queue is cleared, live sources
stop, in-flight commands are cancelled, and later replies and dispatches
are dropped. The error is recorded, and thrown to the caller of
`dispatch` where there is one. In Python it is raised again when the
program's handle is closed, so that an adapter's own `catch` cannot hide
it: the handle is `with Loop(...) as h`, and the exit is where the error
resurfaces. In TypeScript the handle's `failure()` returns it. In the
Effect flavor, a defect inside
an Effect handler is rethrown from a fiber observer, so the plain and
Effect flavors agree.

> [!DRAFT] agent-authored 2026-11-27, vetoable: the front-runner.

What it keeps:

- A defined state after every failure. The model is its last good value,
  nothing is stranded, and no view or source describes a model that no
  longer exists ([stale after a throw][stale]).
- In Python, an error that cannot vanish into an adapter's `catch`
  ([swallowed][swallow]), which includes the Effect flavor's silent
  defect ([defects][defects]).
- A small implementation: in Python, 4 lines in the drain and 3 for the
  re-raise, and the same `except` clause covers every callback the drain runs
  ([cost][cost]).
- Agreement with effect-tea, whose documented rule is that a defect ends
  the run ([prior art][pa]).

What it costs:

- A program cannot survive a bug in `update`. Whoever wants a long-running
  application to carry on must restart the instance.
- In TypeScript a recorded error can reach no one. When `update` throws
  inside a reply that an adapter made within its own `catch`, the adapter
  takes the throw, the fallback reply is dropped, and the error is visible
  only to an application that calls `failure()`. TypeScript has no point
  like the exit of a `with` block, where the program always arrives
  ([surfacing][surf]). So the TypeScript form of this candidate needs a
  notification, and that choice is open inside the candidate, with two
  answers and neither built: an `onFailure` callback in `run`'s options
  (about one line, F7 stays free of `queueMicrotask`; the spike's pick), or
  a `queueMicrotask` rethrow into the host's uncaught-error report (which
  keeps that call in the core for error reporting only, so it conflicts
  with [synchronous draining][sync] dropping it from F7). Python has the
  same question in smaller form: an application waiting inside the `with`
  block learns of the bug only when the block ends
  ([handle][handle]), and whether an `on_error` hook is needed is untested.
- The cost of the policy in TypeScript is not separable from the other
  changes that core made. A throw from `observe` and from `render` while
  starting are tested there; in Python they are covered by the same clause
  and untested.

What it would change in `SPEC.md` if chosen:

- D3, resolved: "A throw from `update`, a handler, a source, `observe` or
  `render` stops the instance and records the error, which the handle
  reports where an adapter cannot swallow it. A failure a handler expects
  is a reply it makes itself." The TypeScript wording adds the
  notification, once the open point above is ruled.
- F9: add that an instance stopped by an error is stopped as by `stop`,
  and that the handle reports the error (in Python by raising it again on
  exit, in TypeScript through `failure()`).
- A.3: `fromEffect` and `fromStream` surface defects, as the spike's
  fiber observer does; the sentence "failures must become replies" stays.
- A.4: the row "Typed failures" for a plain application reads "a throw
  stops the program" in place of "by convention".

[stale]: ../../findings.kb/throw-leaves-loop-stale.md
[swallow]: ../../findings.kb/sync-drain-swallows-update-bugs.md
[defects]: ../../findings.kb/effect-defects-swallowed.md
[cost]: ../../findings.kb/fail-stop-cost.md
[surf]: ../../findings.kb/fail-stop-surfacing.md
[pa]: ../../findings.kb/prior-art-failure-policies.md
[handle]: ../../findings.kb/python-context-manager-handle.md
[sync]: ../dispatch-synchrony.kb/sync-drain.md
