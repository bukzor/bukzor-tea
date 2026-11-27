---
label: PYTHON_CHECKER
standing: open
why:
  - ../python-implementation.md
---

# Which type checker are the typing requirements stated against in Python?

The spec's T1 to T3 say "a compile error" and "inference", which in
TypeScript mean `tsc`. Python has no compiler, and its two main checkers
disagree about this library's code. A Python port must name the checker
under which T1 to T3 are promised.

| | [pyright strict][pyright-c] | [mypy strict][mypy-c] |
|---|---|---|
| T1, a missed message variant | reported at the `match`, naming it | reported |
| T2, a missing handler | reported | not reported once T3 fails |
| T3, no annotations beyond model and message | holds | fails: every `update` needs a return annotation |
| First-order string tags | hold, with two workarounds | fail to narrow |

Evidence: [pyright][pyright], [mypy][mypy]. Other checkers (basedpyright,
pyrefly, ty) were not tried.

> [!DRAFT] agent-authored 2026-11-27, vetoable: recommend
> [pyright strict][pyright-c]. It is the only checker tried under which
> the spec's T3 is true, and under mypy a failure of T3 silently disables
> T2.

## Ruling

[pyright-c]: python-checker.kb/pyright-strict.md
[mypy-c]: python-checker.kb/mypy-strict.md
[pyright]: ../findings.kb/pyright-strict-typing.md
[mypy]: ../findings.kb/mypy-strict-typing.md
