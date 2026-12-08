---
managed-by: Skill(llm-subtask)
status: open
blocked-by:
  - typescript/.claude/port.kb/2026-12-08-005-the-pump-and-the-host.md
required-reading:
  - typescript/.claude/port.kb/CLAUDE.md
  - typescript/.claude/port.md # "Decisions for every unit"
  - typescript/.claude/port.kb/2026-12-08-005-the-pump-and-the-host.md # Decisions and Final report
  - typescript/src/tea/host/host.ts
  - typescript/src/tea/browser.ts
  - typescript/src/canvas.ts # the program a browser host runs first; its BINDINGS and keymap
  - trash/3cab9bb/spec/README.md # "Events and sources" (dense sources, readings), "The host"
  - docs/dev/unruled.kb/01-does-the-canvas-solve-the-keyboard-problem.md # "The strongest case against"
  - ../my-own-shadertoy/apps/bukzor-shadertoy/src/pages/canvas/keys.ts # the owner's; read, write nothing there
  - ../my-own-shadertoy/apps/bukzor-shadertoy/src/lib/keybindings.ts # the owner's isEditable, if the file is there
---

# The browser's world: key-downs, frames, the clock, and drawing

**Parent:** [the plan](../port.md) (stage 2, the second unit)

## Problem Statement

Write the browser's world as modules of the host of unit 005, generic over the
program: a module of `Hold` per source the browser offers (`KeyDown`, from a
`keydown` listener while it is held; `Frame`, from `requestAnimationFrame`
while it is held), a sync module of `Read` that reads `Time` from
`performance.now()` in whole milliseconds, and a module of `Show` made from a
draw function the page hands it. The Python has no browser host; this one is
the TypeScript's own, and the spec's "The host" is what it keeps.

A browser decides two things the Python's host does not, inside the event,
before the program has run: a key typed into an editable element is ignored
(not given), and `preventDefault` is called only for a key that has a command.
Decided (the coordinator's, vetoable): the key-down module is handed a
predicate of which keys have a command, and the page hands it the program's
own bindings read as data, `(key) => keymap(BINDINGS, key) !== null`. Every
other key-down not in an editable element is still given, as the program is
given every key-down. Where `isEditable` comes from: the owner's
`lib/keybindings`, if it is there, ported faithfully; else the plain test
(an `input`, `textarea`, `select`, or `isContentEditable`). Name this module
so it does not read as an edge to `tea/browser.ts` under the Python's naming
of edges (`python/README.md`).

Test in node with what node offers (`EventTarget`, and a fake frame
scheduler handed in): a held source starts and a dropped one stops, an
editable target gives nothing, `preventDefault` exactly for a key with a
command, frames requested only while `Frame` is held. Stage 3's headless
check covers the same in Chromium.

**Checks:** `pnpm check` and `pnpm test` pass.

**Scope (only these files):** one module under `typescript/src/tea/host/`
for the browser's world, named by you, and its test; `typescript/tsconfig.json`,
if the module needs the DOM's types; and this file's sections below.

## Steps

## Decisions

## Open Questions

## Final report
