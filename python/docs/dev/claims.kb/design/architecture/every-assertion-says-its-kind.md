---
label: ASSERTIONS_SORTED
standing: agent
todo: true
why:
  - ../principles/types-carry-the-bounds.md
  - ../principles/total-by-assertion.md
---

# Each assertion in `tea/` says whether a type could have carried it

Every `assert` in `tea/` is marked as a bound no Python type can carry,
which is an outcome of the model, or as a typing defect with what would
retire it.

> [!DRAFT] agent-authored 2026-12-08, `python-rationalize`, vetoable.

Today the eleven assertions outside the tests are unsorted. Two are known
defects of the second kind, held open by the checker and not by the design: an
unperformed cause ([UNPERFORMED_CAUSE][]) and a performer widened at its use,
whose report upstream is
`/python/.claude/todo.kb/2026-12-07-001-Report-the-pyright-inference-gap-upstream.md`.

[UNPERFORMED_CAUSE]: an-unperformed-cause-is-an-error.md
