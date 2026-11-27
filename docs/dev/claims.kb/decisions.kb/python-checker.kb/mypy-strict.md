---
label: PYTHON_CHECKER_MYPY
standing: open
why:
  - ../../findings.kb/mypy-strict-typing.md
---

# T1 to T3 are promised under mypy in strict mode

The Python library's typing requirements are stated against mypy, the
older and more widely installed checker.

What it keeps: the checker most Python projects already run.

What it costs: T3 as written cannot hold. Strict mypy requires a return
annotation on every function, so each `update` and `subscriptions` must
name its command and subscription types, and a program left
unannotated becomes `Any`, which also switches T2 off. First-order
string tags do not narrow at all ([mypy][mypy]).

What it would change in `SPEC.md` if chosen: T3 drops "rarely needs
annotations" for Python, and says instead that `update` and
`subscriptions` are annotated with their return types.

[mypy]: ../../findings.kb/mypy-strict-typing.md
