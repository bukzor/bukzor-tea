---
managed-by: Skill(llm-subtask)
status: done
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

- [x] Library copy without levels: `trash/edge-only-probe/edges/tea/`
- [x] (a) `edges/canvas_reply.py`, (b) `edges/canvas_next_frame.py`, both
      driven by `edges/canvas_test.py`
- [x] (c) `stamped/canvas_stamped.py` on `stamped/tea/` (edges + `Event.at`),
      driven by `stamped/canvas_test.py`

## Decisions

- Frames are a browser source, `browser.Frames`. It gives the frame's `Instant`. In (c) it gives `None` and the time comes from `Event.at`.
- The loop's start keeps today's shape. `Refresh` becomes `arrival: None`, which only the first call has. A separate `start()` was tried, and it cost about 20 lines.
- Script, from 5000 ms: run, two frames, pause, wait (no frames come while paused), step, resume, two frames. A step while paused runs before the resume, so both paused keys are tested.
- The type parameters were renamed `Message`/`Command`. With no level-input, "edge" no longer distinguishes anything.

## Open Questions

- The brief says "step" needs the time while paused. It does not, today or in any variant (`Paused(shows + step_ms)`). Only toggle/resume from paused needs it.
- In (a) and (b) a pause freezes at the last frame drawn, not at the instant of the key. That is what the viewer saw.

## Final report

Checks: in each directory, pyright (with `python/`'s settings), ruff check and
ruff format are clean. Tests: edges 3 passed, stamped 1 passed.
Times shown: (a) `0 0 16 32 32 32 32 48 48 64 80`. (b) `0 0 0 16 16 16 16 32 32 32 48`. (c) `0 0 16 32 40 40 40 56 56 72 88`, which is exactly what today's canvas gives.

Line counts: today 204; (a) 210; (b) 199; (c) 206. Library copy: the
`LevelInput` parameter, `World`, `Watch`, `Refresh`, `Pump.refresh` and
`sample_level` are gone, and none had a reason left. `Now` remains, used only by
(a). Net about −30 lines. (c) adds `at: Instant` to `Event`.

Better in every variant: Help loses `level: None` ×4 and "It reads no
level-input". Canvas loses `level.now` / `None` threading. `init(self)` forces
`Paused(Duration(0))`, which says "a paused clock shows a duration" in place of
`frozen: ... the world reading whose time the paused clock shows`.
Worse in every variant: the clock is a union `Paused | Running`, and the canvas
needs a routing case, `case tea.Event(browser.Frames()): ... clock.update(state.clock, msg)`.

- (a) Worst. `resuming: bool  # it asked the time, and runs once told it` adds a third state.
  Toggling twice before the reply would leave the canvas running unless
  `case "toggle", Paused(shows, resuming=True)` handles it. The test covers this.
  The clock now sends commands, so `tea.Now` is threaded through Canvas's type.
- (b) `view` is `return state.shows`. Its cost is `last_frame: tea.Instant | None  # None until the first frame since it ran`
  and two frame cases. It needs no command and no change to the library. The time
  between a resume and the first frame is not counted, so the shown time never
  jumps.
- (c) The clock reads like today's, and the numbers match. `Occurrence = tuple[Action | Literal["frame"], tea.Instant]` is the
  worst line: a bare tuple. Every event pattern gains `at`, and so would the wire:
  each event in a trace gains its instant.

In all three, the clock knows nothing of keys or the canvas. It names `browser.Frames`, as today it names `Watch(Now())`.
Without levels the programs read no worse than today. The library is smaller,
and the cost lands only on resume. Hand a first reader (b): 65%. (c) is the
choice if exact key-time semantics matter.
Wire: no level is sampled per call and `Refresh` is gone, so `spec/` would owe
both. The replay harness was not ported.
