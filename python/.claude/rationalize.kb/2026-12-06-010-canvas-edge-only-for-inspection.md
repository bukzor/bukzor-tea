---
managed-by: Skill(llm-subtask)
status: done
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

- [x] Library from the probe's copy: `tea/*.py` (levels, `Watch`, `Refresh`, `World` gone; `browser.Frames` added)
- [x] `canvas.py` from `canvas_next_frame.py`; `ask.py`, `replay.py`, both tests follow
- [x] `pump_test.py`: the probe's script (run, two frames, pause, wait, step, resume, two frames)
- [x] One code commit `4fda71e`; this file in a second

## Decisions

- The probe's renames came with it (`EdgeInput`/`EdgeOutput` to `Message`/`Command`, `Refresh` to `arrival: None`): they are the probe's library as inspected.
- `tea.tea` no longer exports `Now`, as nothing outside `tea/` uses it. The class stays in `host.py`.
- README needed no change: it never named levels.
- The pump test has no `Now`; its sources give only while subscribed, so the wait is frames not delivered.

## Open Questions

- `Now` (class in `host.py`) is now used nowhere. Delete it, or propose a criterion that needs it?
- `pump.py` still says "a reconciler for each level-output", and the wire still calls `subscriptions`/`view` `level_out`; both are the spec's words.

## Final report

Checks: pyright, ruff check, ruff format clean. pytest: 10 failed, 8 passed; the
same ten replay tests (stale traces), now failing on the traces' `dispatch`
lines and old shapes. Times in the pump test: 0, 16, 32, 48 (reconciled views).
Deviation: none beyond the Decisions.
Wire: a line loses `level_in`. `edge_in: null` now means only the start (first
call). A frame is `{"event": {"subscription": "Frames", "value": <instant ms>}}`,
and the subscriptions list holds `"Frames"` while the clock runs, not
`{"Watch": "Now"}`. `spec/` owes all of it.
