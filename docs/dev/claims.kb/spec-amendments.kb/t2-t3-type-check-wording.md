---
label: T2_T3_TYPE_CHECK
standing: agent
why:
  - ../python-implementation.md
  - ../findings.kb/pyright-strict-typing.md
---

# T1 to T3 promise a "compile error", which Python does not have

The typing requirements should promise a type-check error under a named
checker, not a compile error.

> [!DRAFT] agent-authored 2026-11-27, vetoable

The sentences now read:

> **T1.** ... Adding a message variant is a compile error in every
> `update` that doesn't handle it.
>
> **T2.** ... A missing one is a compile error.
>
> **T3.** No `any` in the public API. ...

and the acceptance test says "fails to compile". Python has no compile
step; its guarantees come from a checker that the user runs, and the two
main checkers disagree about this library's code ([pyright][pyright]).
In TypeScript a "compile error" already means `tsc`, so the new wording
costs nothing there.

Proposed wording, in each place: "a type-check error under the named
checker" for "a compile error", with the checker named once, beside T1:
"`tsc` in strict mode for TypeScript; for Python, the checker the
Python-checker decision names". In T3, "No `any`" becomes "No `any` or
`Any`". This edit does not choose the Python checker, and does not touch
T3's "rarely needs annotations", which holds in Python under pyright for a
program whose every message is routed, and not under mypy. The edit for
that qualification holds only if pyright is the named checker, so it lives
in the Python-checker decision's pyright candidate.

[pyright]: ../findings.kb/pyright-strict-typing.md
