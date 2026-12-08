---
label: LOUD_FAILURE
standing: agent
why:
  - total-by-assertion.md
  - ../owner-goals/cares.md
---

# A broken rule is refused where it is broken, naming what broke it

A program or a host that breaks a rule of the library is told so, by the
checker or by an assertion, at the line that broke it and in words that
name the offending thing. Carrying on with a wrong answer is the one
outcome the library does not have.

> [!DRAFT] agent-authored 2026-12-08, `python-rationalize`, vetoable.

An implementation that fails silently is not "usable" (`CARES`): its author
learns of the fault from its effects. The plan's criterion says the pump
"fails loudly", and the owner confirmed that reading ([FAILURE][]). Where this
does not yet hold is [EVERY_PREMISE_CHECKED][].

[FAILURE]: ../architecture/a-failed-pump-stays-failed.md
[EVERY_PREMISE_CHECKED]: ../architecture/every-premise-is-checked.md
