---
term: cost of change
formal: [COST_OF_CHANGE, read, edit, leak, R, perturbation, reference changer]
cites:
  - measure/goals.md
  - measure/clean-room/design.md
  - measure/clean-room/procedure.md
  - measure/formalization.md#COST_OF_CHANGE
---

# Cost of change

What the measure is now for, by the owner's ruling of 2026-12-12: among
versions of a program that all behave acceptably, the better one costs
less to change. The cost of one change has three terms: what must be read
to make it safely, starting from an empty memory and searching until
something guarantees the rest is untouched; what must be edited; and what
its callers must change, times their number, which is never known.

It is measured by having a fixed agent make the change and counting the
tokens it reads and writes. Cheap counts made from the code alone are to
be checked against that.
