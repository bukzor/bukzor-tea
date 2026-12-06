---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.kb/2026-12-06-009-probe-canvas-without-levels.md # the probe's record: variant (b), and what the library lost
  - trash/edge-only-probe/edges/canvas_next_frame.py # variant (b): port this
  - trash/edge-only-probe/edges/tea/ # the library copy without levels: port this
---

# The canvas in edge-only form, for the owner to inspect

**Parent:** [the plan](../rationalize.md) (tenth)

## Problem Statement

The owner, 2026-12-06: "please amend canvas.py to edge-only form (and fix any
libraries it uses if/as necessary) so i can see the diff concretetely. intent:
i want to innspect the 'probe's variant (b)'".

So bring the probe's variant (b) into `python/` for real: `canvas.py` as
`canvas_next_frame.py` has it, and the library as the probe's copy has it,
with no level-input anywhere. The design is not ruled; this is a diff to read.
That sets how you work:

- The diff is the deliverable. Keep it to what the change needs, so that every
  changed line is about levels going. No renames or tidying beside it, however
  tempting; put those in Open Questions.
- One commit holds all the code, and nothing else, so `git show` of it is the
  whole change and reverting it is the whole undo. Your handoff file goes in a
  second commit.
- Everything that used a level follows: `ask.py`, `replay.py` (its level
  parsers, and `level_in` in a trace's lines), the pump, both tests,
  `README.md`. `tea/tea.py` exports only what is still used outside `tea/`.
- The traces under `spec/` carry `level_in`. They are stale already and not
  yours; the same ten replay tests may fail, for whatever reason they now do.
  Say in the Final report what a trace's line became.
- Port the probe's scripted run (run, pause, wait, step, resume, asserting the
  times shown) into `pump_test.py`, replacing what tested the level.

**Scope (only these files):** `python/*.py`, `python/tea/**`, `python/README.md`,
this file.

## Steps

## Decisions

## Open Questions

## Final report
