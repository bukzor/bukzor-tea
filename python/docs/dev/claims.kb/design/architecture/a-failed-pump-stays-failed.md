---
label: FAILURE
standing: user
why:
  - ../principles/total-by-assertion.md
  - ../principles/failure-is-loud.md
---

# A pump that raised fails loudly and takes nothing more

At any exception in a drain the pump raises it, and every later call
raises `Failed`. It does not drop the message and carry on. The spec
states an `AssertionError` as an outcome the model has, and promises
nothing after any other exception.

> [!@bukzor] a6eaef15 line 3279, of that reading of their words on totality:
> "the first reading is right; you nailed it"

A failed pump does nothing else: it does not stop the sources, clear the
queue, or give the program the failure. That part is the agent's
(`/python/.claude/rationalize.md`, "Vetoable, not waiting", item 8).
