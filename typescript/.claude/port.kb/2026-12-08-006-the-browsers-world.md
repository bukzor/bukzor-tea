---
managed-by: Skill(llm-subtask)
status: done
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

- [x] `src/tea/host/browsing.ts`: `keyDowns`, `frames`, `CLOCK`, `drawing`;
      `"DOM"` added to `tsconfig.json`'s `lib`.
- [x] `browsing.test.ts`; each test observed failing under a mutant.

## Decisions

- **Named `browsing.ts`**, beside `hosting.ts` and `testing.ts`: not an edge's
  name. It imports `../browser.ts` directly, the host's only importer of it, so
  it is that edge in fact; a separate edge module was outside the file list.
- **Each source its own module of `Hold`**, as the spec's "two sources are two
  modules": `keyDowns(target, hasCommand)` and `frames(scheduler)`, where the
  page hands `window` to both. A source is held if `Hold` names its class or one
  above it, as the Python's `Bell` tests.
- **Key-downs:** the default is prevented before the give, as in the owner's
  handler, so a throwing give still leaves it prevented. A key-down is given
  only while `KeyDown` is held; unheld, no listener, so no default is prevented.
- **Frames:** one request at a time; the next is requested after the give, so
  a host that has failed requests no more frames (the old `frames.ts` requested
  first, and would keep a failed host throwing each frame).
- **`isEditable`** is the owner's `lib/keybindings.ts`, word for word, and
  private. Node has no elements, so the test sets fakes on `globalThis`
  (`Object.assign`, no cast) rather than the module taking the predicate.
- **`CLOCK`**, a constant: `SyncPerformer(Read, ...)` of `performance.now()`
  floored. Its test asserts a whole number only.
- **`drawing(draw)`**, where `draw(view, give)` is also handed the `give` for
  what its inputs name. Not tested: one line, and stage 3 draws through it.
- The page's composition type-checks with the canvas:
  `/trash/bridge-024/006/compose.ts`.

## Open Questions

- None for the Python or the spec.

## Final report

`pnpm check` clean; `pnpm test` passes 62, 5 of them new. 10 mutants of
`browsing.ts`, all killed (`/trash/bridge-024/006/mutate.sh`): the editable
guard, either way of getting `preventDefault` wrong, the listener left on, a
source taken as always held, the request not cancelled, not renewed, or
doubled, the clock unfloored, the frame not given.

Deviation from the brief: none in its file list. Where it lives:
`typescript/src/tea/host/browsing.ts` and its test; `tsconfig.json`'s `lib`.
Not exported from `host.ts`, whose facade is outside this scope: the page
imports `tea/host/browsing.ts` whole, as a test imports `testing.ts`; the
coordinator may add `export * as browsing` there.

For `typescript/README.md`: `browsing.ts` has no Python counterpart; the
browser host is the TypeScript's own. To simplify: `drawing` is a one-line
wrapper the page could inline as `new Performer(Show<View>, ...)`; kept as the
brief names it.
