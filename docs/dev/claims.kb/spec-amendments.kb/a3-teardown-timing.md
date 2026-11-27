---
label: A3_TEARDOWN_TIMING
standing: agent
why:
  - ../findings.kb/effect-cancellation-finalizers.md
---

# A.3 and A.4 should not imply that teardown has finished when `cancel()` returns

The spec should say that an Effect handler's finalizers may run after the
cancel function returns, so no caller may rely on them having run.

> [!DRAFT] agent-authored 2026-11-27, vetoable

A.3 now reads, in part:

> Cancelling interrupts the fiber, which runs its finalizers.

and A.4's row "Cleanup on stop" says "fiber interruption and finalizers".
Neither gives a time. The spike found that on Effect 4.1.6 the finalizer has
run by the time `cancel()` returns, and on Effect 3 it ran a tick later
([finding][f]; the 3 result is the spike's hand check and is not
reproducible from the repository). A reader would take the first from the
sentence, and a program that relied on it would break on the other major.

Proposed addition to A.3, after that sentence:

> Whether the finalizers have run when the cancel function returns depends
> on the Effect version. Nothing may rely on it; `stop` promises only that
> cancellation has begun.

[f]: ../findings.kb/effect-cancellation-finalizers.md
