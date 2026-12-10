---
label: DECLARED_AS_VALUES
standing: agent
why:
  - ../owner-goals/formal.md
  - solve-the-class-not-the-case.md
  - a-definition-and-a-fast-implementation.md
---

# What a program wants of its surroundings is declared as a value

A program says what it wants (to be given events, to have something
caused, to be watched) by returning or holding a value that says so. The
surroundings read the value and act. Nothing is wanted by a call made
from inside a pure function, or by a rule about where code sits.

> [!@bukzor] a6eaef15 line 836: "i'd think we want a declarative edge
> configuration. if we rejigger a bit, does that fit (well!) into anything
> we already have? for example, can that ("edge configuration") be
> construed as a subscription?"

> [!@bukzor] a6eaef15 line 866, of monitors: "the intent is to avoid ad-hoc
> special casas about where/how to tqake traces but isntead allow it to be
> explicitly denoted/configured."

> [!DRAFT] agent-authored 2026-12-08, `python-rationalize`, vetoable: the
> general rule, from those two instances.

A value can be compared, traced, replayed and given a formal meaning; a call
cannot. It is also what lets an engine serve the want "in hardware" ([a fast
implementation][fast]).

[fast]: a-definition-and-a-fast-implementation.md
