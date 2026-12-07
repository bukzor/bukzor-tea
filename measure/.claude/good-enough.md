---
managed-by: Skill(llm-subtask)
status: done
---

# Plan: the scorer, good enough to use

**Closed** 2026-12-07: commits 9c3ee44 to the close commit, `git log -- measure/`.
The handoff files are in that history (`git log -- measure/.claude/good-enough.kb/`).

> [!DRAFT] agent-authored 2026-12-07 by the session `design-scorer`, which
> runs it; vetoable. The owner, 2026-12-07: "the acceptance criteria are
> clean-cut enough that you can handle this on your own."

**Goal:** the brief's "Good enough to use", items 1-6:
[`../../.claude/todo.kb/2026-12-07-000-A-scorer-for-what-a-reader-must-resolve-per-part.md`][brief].
The model is [`../README.md`][model]; the interfaces are the stubs in
`../scorer/` (`parts.py`, `columns.py`, `score.py`), each owned by the unit
that fills it.

## Waves

1. Units that need only the stubs, in parallel:
   - [x] [001 parts](good-enough.kb/2026-12-07-001-parts.md): names by scope
   - [x] [002 columns](good-enough.kb/2026-12-07-002-columns.md): components,
         columns, the composite
   - [x] [003 pairs](good-enough.kb/2026-12-07-003-pairs.md): the labelled
         pairs, found in git and the plan
   - [x] [004 properties](good-enough.kb/2026-12-07-004-properties.md): the two
         properties as tests, written from the brief alone
2. Once wave 1 is accepted:
   - [x] [005 commands](good-enough.kb/2026-12-07-005-commands.md): `score`, `compare`, `calibrate`; the prototype retired
3. The coordinator: calibrate, and amend the model until the pairs agree in
   sign, or record each disagreement as a defect or a question.
   - [x] [006 weights per path](good-enough.kb/2026-12-07-006-weights-per-path.md):
         what each path gives; loops' early exits
   - [x] [007 comprehensions](good-enough.kb/2026-12-07-007-comprehensions.md):
         counted as the loops they abbreviate
   - [x] The coordinator: a loop is its body's cases, not taken-or-not
         (007's Open Question). `calibrate`: 4 of 5; 022 is a question.

[brief]: ../../.claude/todo.kb/2026-12-07-000-A-scorer-for-what-a-reader-must-resolve-per-part.md
[model]: ../README.md
