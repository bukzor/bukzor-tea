---
label: F7_ENVIRONMENT
standing: agent
why:
  - ../python-implementation.md
---

# F7 names `queueMicrotask`, which only JavaScript has

F7's list of what the core needs should name the language's standard
library, not a JavaScript function.

> [!DRAFT] agent-authored 2026-11-27, vetoable

F7 now reads, in part:

> The core uses no DOM APIs: it needs only the language and
> `queueMicrotask`, so it runs unchanged in a worker or in Node.

The Python loop needs only the standard library and no event loop;
Python has no `queueMicrotask` without one, and the core stays
synchronous ([Python loop][pl]). So "the language and `queueMicrotask`"
is true only of JavaScript. Whether the TypeScript core keeps
`queueMicrotask` at all is a decision (dispatch synchrony); the
standard-library wording is true whichever way that goes, because
`queueMicrotask` is part of JavaScript's.

Proposed text for the first half of that sentence:

> The core uses no DOM APIs: it needs only the language's standard
> library and no event loop of its own, so it runs headless.

The closing clause, "so it runs unchanged in a worker or in Node", is not
edited here. It is the worker-split decision's, and in Python it
needs the thread sentence of [F8][f8].

[pl]: ../../../../spikes/python-loop/README.md#f7-f8-f9-which-sentences-are-true-only-of-javascript
[f8]: f8-thread-confinement.md
