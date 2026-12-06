---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md # the standard, and "The program is the reader"
  - python/tea/machine.py
  - python/tea/host.py
  - python/tea/loop.py
  - python/canvas.py # the program to rewrite; every use of its level-input is the subject
  - python/pump_test.py # how the canvas is driven today
---

# Probe: the canvas with no level-input

**Parent:** [the plan](../rationalize.md) (ninth; a probe, which changes nothing in `python/`)

## Problem Statement

The owner is weighing whether a machine should have a level-input at all, or
only edges: `update(state, message)`, `view(state)`, `subscriptions(state)`,
with anything level-like built on top or done without. Their words: "The Level
stuff is causing more headache than it's preventing", and "KISS? Can we do
without all this, entirely?" The Lean kernel's machine already has no level.
The one program that reads a level is `canvas.py`, which reads the time. So the
evidence the owner needs is that program written with edges only, to see what
it costs where it is read.

Build it in `trash/edge-only-probe/` at the repo root, as a copy of what you
need from `python/`, changed. Nothing under `python/` changes but this file.

- `Machine` there has no `LevelInput`. `World`, `Watch`, `Refresh` and
  `sample_level` should have no reason left to exist; if one does, that is a
  finding.
- The time reaches the canvas only as messages. While the clock runs it wants
  a source of frames, each giving the `Instant`; while it is paused it wants
  none, as `Watch(Now())` is held today only while running.
- The hard case is a key pressed while paused: "resume", and "step" (one frame
  on), need the time now, and no frame has arrived since the pause. Write each
  way you can see and compare them as user code. At least: (a) sending `Now()`
  and acting on its `Reply`; (b) acting on the next frame, once frames resume;
  (c) every event carrying the instant it happened. Say for each what the
  clock's state and `update` become, and whether the clock's part still knows
  nothing about keys or the canvas.
- Drive each variant through run, pause, wait, resume, step with a scripted
  host and assert the times its view shows, so the comparison is of programs
  that work. Under the checker's settings in `python/pyproject.toml`, clean.

Report, in the Final report: for each variant the line count of the program
beside today's `canvas.py`, the lines that got worse and the lines that got
better, quoted; what was deleted from the library's copy; and which variant you
would hand a first reader, with your confidence. If doing without levels reads
worse than today, say that as plainly.

**Scope (only these files):** `trash/edge-only-probe/**` (untracked), this file.

## Steps

## Decisions

## Open Questions

## Final report
