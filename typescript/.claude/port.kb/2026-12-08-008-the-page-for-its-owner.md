---
managed-by: Skill(llm-subtask)
status: done
blocked-by:
  - typescript/.claude/port.kb/2026-12-08-007-the-page.md
required-reading:
  - typescript/.claude/port.kb/CLAUDE.md
  - typescript/.claude/port.md
  - typescript/.claude/port.kb/2026-12-08-005-the-pump-and-the-host.md # Decisions, Final report
  - typescript/.claude/port.kb/2026-12-08-006-the-browsers-world.md # Decisions, Final report
  - typescript/.claude/port.kb/2026-12-08-007-the-page.md # Decisions, Final report
  - docs/dev/unruled.kb/01-does-the-canvas-solve-the-keyboard-problem.md # the question this page answers, and the strongest case against
  - docs/dev/unruled.kb/02-may-a-program-carry-a-fraction.md
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/2026-12-08-024-typescript-follows-the-python.md # Decisions: how the host learns which keys have a command
  - typescript/page/README.md # as of 2026-12-04: its shape, which worked for the owner; its content is stale
  - typescript/page/ # as unit 007 left it
  - typescript/src/canvas.ts
  - typescript/src/tea/host/browsing.ts
  - typescript/README.md
  - ../my-own-shadertoy/apps/bukzor-shadertoy/src/pages/canvas/ # the owner's keys.ts, main.ts, app.ts, index.html; read, write nothing there
  - ../my-own-shadertoy/apps/bukzor-shadertoy/README.md # the owner's milestones
---

# The page's README, for its owner; and the binding's README brought up to date

**Parent:** [the plan](../port.md) (stage 3, the last unit)

## Problem Statement

Rewrite `typescript/page/README.md` for one reader, the author of
`my-own-shadertoy`, who will judge from it whether this design solves their
keyboard problem (the question in `unruled.kb/01-*`). Start from their
`keys.ts`, whose `run(command)` has no body, and show where each of its parts
went: their file beside ours, line for line, what is the same and what moved
(the keymap and the help lines into the program, `canvas.ts`; the editable
check and `preventDefault` into the browser's world, `browsing.ts`, fed by the
program's own bindings). Then one key-down, start to finish, through the
host. Then what each part of their app becomes, what does not carry over (a
fraction, as their `Zoom`'s `1.25`: `unruled.kb/02-*`), and what bringing it
into `my-own-shadertoy` would take, in steps they could follow. Then the
headless check. Keep the old README's shape where it served; replace its
content, which states the design of 2026-12-04. Say plainly what the design
does not yet answer, the strongest case against included: a keymap that
changes with the program's state.

Two things the coordinator's review of stage 2 found, which the README says
(the bridge brief, item 2): a key pressed with Ctrl, Meta or Alt is not the
page's, and is neither given nor prevented, so Ctrl+R still reloads with `r`
bound (`browsing.ts`, `isChord`); and a held key
repeats, each repeat a `KeyDown` like the first, as `KeyDown` carries `key`
alone where the owner's `KeyInput` also picks `repeat` and the modifiers.
Whether it should is the owner's question, in `unruled.kb/01-*`: point there,
do not answer it.

Then bring `typescript/README.md` up to date with stages 2 and 3: the host
layer, `browsing.ts` (the TypeScript's own, with no Python counterpart), the
page, the scripts, and the differences units 005 to 007 listed for it.

Write for the reader, by `~/.claude/must-read.kb/before/editing-documentation.md`:
no history of the old page, reference-style links. Every claim about what the
page does is one the code or the check bears out; name the file.

**Checks:** `pnpm check`, `pnpm test` and `pnpm page:check` still pass.

**Scope (only these files):** `typescript/page/README.md`,
`typescript/README.md`, and this file's sections below.

## Steps

- [x] `page/README.md` rewritten for the owner (`f784e04`).
- [x] `typescript/README.md` brought up to stages 2 and 3 (`4f9158e`).
- [x] Checks rerun.

## Decisions

- **Their `keys.ts` as a table**, one row per part of their file, then
  `main.ts`'s listener in prose: "line for line" without pasting both files.
- **Their walk is Space while paused**: it shows both `Hold` (frames start)
  and a view unchanged (nothing drawn) before the first frame's `Show`.
- **"Bringing it in" was tried, not guessed**: `src/tea/` without tests,
  `canvas.ts`, `page/main.ts` and `draw.ts` type-check under their
  `tsconfig.base.json` plus `allowImportingTsExtensions`, and fail without it
  (`/trash/bridge-024/008/try/`). The README states that, and only that.
- **Milestone 0.4's `THIRD_USE` and their 0.3-first ruling are named** in
  the steps: this design is the abstraction 0.4 declines, so the owner should
  hear it from the page, not find it.
- **Repeat is claimed from the code** (`keyDowns` reads no `repeat`); no test
  bears it out. Chord is borne out by `browsing.test.ts`, and the README says
  that is where.
- Not answered, only pointed at: unruled 01 (repeat, chords) and 02
  (fractions), as briefed.

## Open Questions

- None for the Python or the spec.

## Final report

`pnpm check` clean; `pnpm test` 63 pass; `pnpm page:check` 2 pass.

Deviations: none from the file list. `typescript/README.md`'s "Not here" no
longer says "no way to write a trace": the host now exists, and "never
written here" under Checks already says it.

Where: `typescript/page/README.md` (`f784e04`), `typescript/README.md`
(`4f9158e`).

To simplify: `draw.ts`'s own adapter setup is what step 3 of the page's
README replaces; once the page lives in `my-own-shadertoy`, it goes.
