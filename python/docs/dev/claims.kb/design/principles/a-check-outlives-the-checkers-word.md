---
label: CHECK_OUTLIVES_CHECKER
standing: agent
why:
  - types-carry-the-bounds.md
  - total-by-assertion.md
---
 # A run-time check is deleted when the type is shown to refuse every form of
the fault

The type carries its part and the assertion the rest. An assertion goes
only when a test shows the checker refusing each form in which an author
can write the fault: built in one expression, built in steps, inferred at
the point of use. The checker passing one form shows nothing about the
others.

> [!DRAFT] agent-authored 2026-12-08, `python-rationalize`, vetoable.

The checker's refusal of a host that leaves a cause unperformed was found
false three times, and twice the assertion had already been deleted on its
word (`/python/.claude/rationalize.md`, "Vetoable, not waiting", item 19).