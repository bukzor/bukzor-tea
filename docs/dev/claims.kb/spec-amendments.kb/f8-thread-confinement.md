---
label: F8_THREAD_CONFINEMENT
standing: agent
why:
  - ../python-implementation.md
  - ../findings.kb/python-thread-affinity.md
---

# F8's one-at-a-time guarantee needs one owning thread, which JavaScript gives for free

F8 should state that each instance is owned by one thread and that an
adapter whose work finishes elsewhere marshals its reply back.

> [!DRAFT] agent-authored 2026-11-27, vetoable

F8 now reads, in part:

> Messages are processed one at a time, in dispatch order, with no
> re-entrancy.

In JavaScript this follows from there being one thread. In Python a
handler can reply from a `threading.Thread`, which would run `update`,
the handlers and `render` on that thread, and "dispatch order" has no
meaning across threads. The Python loop made the sentence true by
recording its owning thread and refusing `dispatch` and `stop` from any
other (5 lines); it needed no lock, and a lock would let `update` run
on arbitrary threads ([Python loop][pl], [finding][f]). A JavaScript
core meets the new sentence without any code.

Proposed addition after that sentence:

> Each instance is owned by the thread that created it. An adapter whose
> work finishes on another thread or event loop marshals its reply back
> to the owner; a call to `dispatch` or `stop` from any other thread is
> an error.

The evidence that the unguarded race corrupts anything is weak: with the
guard removed, 8 threads dispatching 16000 messages lost none in four
runs. What did show up in every run was `update` executing on a worker
thread, which is the failure this sentence rules out. Refusing, rather
than marshalling automatically, is the spike's choice and not tested
against an alternative.

[pl]: ../../../../spikes/python-loop/README.md#where-the-port-is-not-mechanical
[f]: ../findings.kb/python-thread-affinity.md
