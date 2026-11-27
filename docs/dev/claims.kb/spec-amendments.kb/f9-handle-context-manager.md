---
label: F9_CONTEXT_MANAGER
standing: agent
why:
  - ../python-implementation.md
---

# F9 should say that in Python the handle is also a context manager

F9 should add that a Python handle is a context manager whose exit calls
`stop`.

> [!DRAFT] agent-authored 2026-11-27, vetoable

F9 now reads, in part:

> `run` returns a handle with `dispatch` and `stop`.

Every other sentence of F9 held in the Python loop, with this one
qualification: `with Loop(...) as h:` is the natural handle, because
leaving the block stops the program ([Python loop][pl]). Nothing in the
spec says a handle may be more than `dispatch` and `stop`, so a Python
reader cannot tell whether the context manager is allowed.

Proposed addition:

> In Python the handle is also a context manager: leaving its `with`
> block calls `stop`. `stop` must be called from the owning thread.

This edit says nothing about when the program starts (in the constructor
or on entry) or about what exit does with a recorded error. Those wait
on the handle-start and failure-policy decisions, and the sentence is
true whichever way they go.

[pl]: ../../../../spikes/python-loop/README.md#cancel-stop-and-the-handle
