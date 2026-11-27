---
label: PYTHON_HANDLE_START_IN_CONSTRUCTOR
standing: open
why:
  - ../../findings.kb/python-context-manager-handle.md
  - ../../findings.kb/fail-stop-cost.md
---

# `Loop(...)` starts the program; the `with` block only arranges the exit

Creating a `Loop` runs the program's first step: it performs the `init`
commands, reconciles the first subscriptions and renders, as `run` does in
TypeScript. The object it returns is already live, and it is also a context
manager: `with Loop(...) as h:` stops the program on exit and re-raises any
recorded error. This is how the Python spike is written.

What it keeps:

- The same shape as TypeScript's `run`, so the F9 sentence "returns a
  handle" holds in both languages with one wording.
- A loop usable without `with`: a framework that owns the lifecycle can
  hold the object and call `stop()` itself.
- A tested failing start: when a source cannot start, the constructor
  raises, and the sources already started are stopped
  ([fail-stop][cost]).

What it costs:

- Forgetting `with` leaves a running program that nothing stops, and a
  swallowed error that nothing re-raises.
- A failing start raises from the constructor, so the caller never holds a
  handle with which to clean up; the loop must do all the cleaning itself.
- Open point, untested: whether an `on_error` hook is needed beside the
  re-raise on exit.

What it would change in `SPEC.md` if chosen:

- F9: "`run` returns a handle with `dispatch` and `stop`. In Python,
  constructing the loop starts it, and the handle is also a context
  manager that stops it on exit." The context-manager sentence is the
  separate [F9 amendment][f9].

[cost]: ../../findings.kb/fail-stop-cost.md
[f9]: ../../spec-amendments.kb/f9-handle-context-manager.md
