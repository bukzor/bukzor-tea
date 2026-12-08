---
label: SWEEP_THE_CLASS
standing: agent
why:
  - review-until-a-cold-reader-finds-nothing.md
  - ../principles/decide-on-incremental-cost.md
  - ../principles/solve-the-class-not-the-case.md
---

# A fault found twice is a class, swept whole by one agent

When reviews keep finding one kind of fault, one at a time, one agent is
given that kind as its sole focus and sweeps every surface an author can
touch, exhaustively and not by suspicion.

> [!@bukzor] a6eaef15 line 4355: "it may be cost-saving to create an agent with
> that sole focus"

> [!DRAFT] agent-authored 2026-12-08, `python-rationalize`, vetoable: the
> rule, from their suggestion.

Four reviews had each found one "passes the checker, fails at run time" fault;
the sweep found seven in one run. Its limit: the sweep tested each constructor
alone, and missed the fault that appears only where a type is inferred at its
use.