---
label: PYTHON_HANDLE_START_IN_ENTER
standing: open
why:
  - ../../findings.kb/python-context-manager-handle.md
  - ../../findings.kb/fail-stop-cost.md
---

# `Loop(...)` builds an inert object; entering the `with` block starts the program

Creating a `Loop` only records the program and its handlers. Nothing runs
until `__enter__`, which performs the `init` commands, reconciles and
renders. `__exit__` stops the program and re-raises any recorded error. A
program can only be run inside a `with` statement. No spike built this; what
follows is argued from the constructor version.

What it keeps:

- Every started program has an exit that stops it, and so a place where a
  swallowed error is re-raised. Forgetting `with` does nothing, visibly.
- Construction has no effects: the object can be built, passed around and
  inspected before anything runs.

What it costs:

- A different shape from TypeScript's `run`, which returns a running
  handle; the spec's F9 would need two wordings.
- A framework that owns the lifecycle needs a second way in, such as a
  `start()` method, which brings back the forgot-to-stop case.
- A failing start raises from `__enter__`, and Python then does not call
  `__exit__`. So `__enter__` must stop the sources it started itself, the
  same cleanup the constructor does now ([fail-stop][cost]).
- Open point, untested: whether an `on_error` hook is needed beside the
  re-raise on exit.

What it would change in `SPEC.md` if chosen:

- F9: "In Python the handle is a context manager that starts the program
  on entering and stops it on exit. Constructing it runs nothing."

[cost]: ../../findings.kb/fail-stop-cost.md
