---
label: PYTHON_CHECKER_PYRIGHT
standing: agent
why:
  - ../../findings.kb/pyright-strict-typing.md
  - ../../findings.kb/mypy-strict-typing.md
---

# T1 to T3 are promised under pyright in strict mode

The Python library's typing requirements are stated, tested and kept
under pyright in strict mode. Users on another checker get whatever it
gives them.

> [!DRAFT] agent-authored 2026-11-27, vetoable: the front-runner.

What it keeps: T1, T2 and T3 as the spec writes them, for every
reply-routing design ([pyright][pyright]). A missed message variant is
reported at the `match` with its name, which is better than TypeScript's
error.

What it costs: a mypy user loses T3 and, through it, T2: a missing
handler goes unreported unless every `update` and `subscriptions` is
annotated with its command and subscription types ([mypy][mypy]). The
library's documentation would have to say so.

What it would change in `SPEC.md` if chosen: T2 and T3 say "a
type-check error under the named checker (`tsc` strict; pyright
strict)".

[pyright]: ../../findings.kb/pyright-strict-typing.md
[mypy]: ../../findings.kb/mypy-strict-typing.md
