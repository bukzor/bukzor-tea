---
label: SIBLING_TESTS
standing: user
why:
  - ../principles/code-is-grouped-by-property.md
  - the-public-interface-is-tea-tea-py.md
---

# A test is the sibling of what it tests

`x.py` is tested by `x_test.py` beside it, and the public interface holds
nothing that only a test uses.

> [!@bukzor] 2026-12-06, relayed as verbatim by the session >
`bukzor-tea-git-63` and quoted in `/python/.claude/rationalize.md`, "The
owner's rulings": > "remove items from te4a.py that are only "exerntally" used
by tests -- > any such tests should "move in" as sibling files, x.py tested by
> x_test.py"