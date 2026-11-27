---
label: PYTHON_HANDLE_START
standing: open
why:
  - ../python-implementation.md
  - failure-policy.md
---

# In Python, does the program start when the `Loop` is created or when its `with` block is entered?

The spec's F9 says `run` returns a handle with `dispatch` and `stop`. The
Python loop's handle is a context manager, which stops the program when
the `with` block exits and re-raises there any error the program recorded
([handle][handle]). That leaves open where the program's first step, the
`init` commands and the first reconcile, happens. Two candidates:

- [Start in the constructor][ctor]: `Loop(...)` starts the program, as the
  TypeScript `run` does. `with Loop(...) as h:` then only arranges the
  exit.
- [Start on entering][enter]: `Loop(...)` builds an inert object, and
  `__enter__` starts the program. The `with` statement is the only way to
  run one.

| | Start in the constructor | Start on entering |
|---|---|---|
| Matches TypeScript's `run` returning a running handle | yes | no |
| Usable without `with`, with a manual `stop()` | yes | needs a second `start()` method |
| Forgetting `with` | runs anyway; nothing stops it and a swallowed error is never re-raised | does nothing, visibly |
| Every started program has a matching exit | no | yes |
| A failure while starting | the constructor raises; the loop stops the sources it started, and the caller never gets a handle | `__enter__` raises; `__exit__` is not called, so start must clean up the same way |
| Tried in code | yes, in the loop spike with a test for the failing start, and in the integrated core | no |

Rows come from [the handle finding][handle] and [fail-stop's
cost][cost], which shows the constructor stopping the sources it had
started when a start fails.

A second question rides on this one, with no candidates yet and nothing
tested: whether an `on_error` hook is needed beside the re-raise on exit,
for an application that sits in `await` inside the `with` block and would
otherwise learn of a bug only when the block ends. TypeScript has the same
question in larger form, since it has no exit at all; it is an open point
inside the fail-stop candidate of [the failure policy][fp] ([where each
error surfaces][surf]).

No front-runner. What would produce one: a Python program written against
both, in particular one that needs to start the loop outside a `with`
(a framework that owns the lifecycle), or one that wants the error before
the block exits.

## Ruling

[ctor]: python-handle.kb/start-in-constructor.md
[enter]: python-handle.kb/start-in-enter.md
[handle]: ../findings.kb/python-context-manager-handle.md
[cost]: ../findings.kb/fail-stop-cost.md
[fp]: failure-policy.md
[surf]: ../findings.kb/fail-stop-surfacing.md
