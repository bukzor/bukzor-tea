---
label: ACCEPTANCE_FUNCTION_WORDING
standing: agent
why:
  - ../python-implementation.md
---

# In Python a class is callable, so "no function appears" is ambiguous

The acceptance test's "no function appears" should say that a class is not
a function for its purpose.

> [!DRAFT] agent-authored 2026-11-27, vetoable

The acceptance test now says:

> Write three small programs in which no function appears in any model,
> message, command or subscription

In Python every message class and every leaf class is callable, so the
sentence can be read as forbidding the classes the whole design uses
([Python types][pt]). Proposed text:

> ... in which no function appears in any model, message, command or
> subscription (a class used as a data type is not a function here)

Deviation from the first plan, which was to reword the sentence as "no
closure or lambda; only module-level named values". That wording admits
a named module-level function as a route, which is exactly what the
Elm-style candidate of reply routing needs and what the spec's present
sentence rules out, so it would pre-judge that decision. The text above
leaves the sentence as strict as it is. If the constructor-tag candidate
wins, its own file records whether its constructor counts.

[pt]: ../../../../spikes/python-types/README.md#spec-sentences-true-only-of-typescript-or-javascript
