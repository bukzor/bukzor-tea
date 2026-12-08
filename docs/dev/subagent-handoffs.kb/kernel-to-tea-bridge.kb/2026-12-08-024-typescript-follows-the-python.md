---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/CLAUDE.md
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.md # "Success criteria"
  - python/README.md # how `tea/` is cut, and which layer a binding ports, implements, or writes for itself
  - spec/README.md # whole; "A binding is checked by these traces when..." says what replay asks of you
  - python/.claude/rationalize.kb/CLAUDE.md # "The standard", "The program is the reader", "Minimality": the owner's, for code in any language
  - docs/dev/unruled.kb/01-does-the-canvas-solve-the-keyboard-problem.md # the question your page answers, and the strongest case against
  - docs/dev/claims.kb/generalized-mvc.md # KEYBOARD_PROBLEM, ACCEPTANCE; its head note first
  - typescript/README.md # the design of 2026-12-04, which you replace
  - typescript/page/README.md # the mapping from the owner's `keys.ts`, as it stood
---

# `typescript/` follows the Python: the binding, and the canvas page

**Parent:** [the bridge plan][plan]

## Problem Statement

For a new session, `typescript-port`. This brief makes you the writer of
`typescript/` (the licenses table in `/CLAUDE.md` has your row).

The goal is the plan's third success criterion: a page the owner looks at and
believes solves their keyboard problem (the ledger's KEYBOARD_PROBLEM), on a
TypeScript binding that the Python's traces check. The owner's measure:
"formalism is rigorous and simple, implementation is useful and usable."

`typescript/` holds the design of 2026-12-04, and `pnpm test` fails since the
traces changed. Whether you port it or write it anew is yours to decide; the
kernel session wrote its library anew, for the reason in
`docs/dev/mealy-kernel/docs/decisions.md`, D-019.

The reference is the Python and `spec/` at one commit, `3cab9bb` (2026-12-08).
`/trash/3cab9bb/` is a clean export of its `python/` and `spec/`, where its
checks pass: pyright 0, ruff clean, 145 passed, the layering holds. Read a
commit, not the working tree, which a later unit may be changing.
`python/README.md` says which layer is which: you port `tea/core`, you
implement `tea/record` to be checked by the traces, and the host is your own.

It is more than one sitting. Plan it as units of your own, in your own
directory, and run them (`Skill(subagent-handoffs)`); this file is the brief for
the whole. Record your plan's path under Decisions, keep Steps current, and
send `done` at the end of each stage.

1. The core and the record, checked by replay. Every trace under
   `spec/*/traces/` is replayed exactly by `pnpm test`, against your run, with
   the programs those traces are of written in TypeScript as the Python's
   are. The traces are the Python's files: replay them, and never write or
   edit one. A reader of the Python should be able to read yours beside it,
   so names and module boundaries follow the Python's where TypeScript lets
   them; `typescript/README.md` says where they differ and why.

   **Reviewed by the coordinator (2026-12-08, of `d7c8d51`): accepted.** In
   a clean export (`/trash/d7c8d51/`), `pnpm check` is clean and `pnpm test`
   passes 39. The checker is not silenced: no `any`, no cast, and each
   `@ts-expect-error` is a test that it refuses a wrong place. Three faults
   put in by hand each failed one test and no more: the run's rule before
   065 (`held-again-within-an-event.jsonl`), one number of a canvas trace's
   last record, and a trace `src/traces.ts` does not list. `run.ts` reads
   beside the Python's, rule for rule. Two things to know:
   - Only that one trace tells the run's rule of 065 from the old one.
     `run.test.ts` has neither of the Python's two cases of it
     (`run_test.py`, "a sample dropped and taken up again within an
     event").
   - `key(true)` is not `key(1)`, where the Python's `==` holds them equal:
     so a view that goes from `Flag(True)` to `Flag(1)` is shown again here
     and not there. Your README says so, and it is the owner's question of
     fractions. No trace holds such a pair.
2. The browser's host. A browser must decide two things that the Python's
   host does not, and inside the event, before the program has run: a key
   typed into an editable element is ignored, and `preventDefault` is called
   only for a key that has a command. How the host learns which keys have a
   command is yours to choose, and the page's README says it.

   **Reviewed by the coordinator (2026-12-08, of `4025df9`): accepted, with
   one fault to mend.** In a clean export `pnpm check` is clean and `pnpm
   test` passes 62. `keyDowns` makes the owner's two decisions in the
   owner's order, with their `isEditable` word for word, and each is tested:
   a key typed into an editable element given, and one test fails; the
   default prevented for every key, and another does.

   The fault: a chord is taken for its key. With `r` bound, as the canvas
   binds it, Ctrl+R and Cmd+R have their default prevented and give
   `KeyDown("r")`: the canvas resumes where the browser would reload the
   page (probed in `/trash/4025df9/`, with `ctrlKey` and `metaKey` set on
   the event). The owner's `KeyInput` picks `ctrlKey`, `metaKey`, `altKey`
   and `repeat` beside `key` (their `lib/keybindings.ts`), and `KeyDown`
   carries `key` alone. The host can mend the chord by itself: a key-down
   with one of those three held is not the page's, as one typed into an
   input is not. What a held key does cannot be told without the event
   carrying `repeat`: the page's README says what yours does. Whether
   `KeyDown` should carry what `KeyInput` picks is asked of the owner, in
   `docs/dev/unruled.kb/01-does-the-canvas-solve-the-keyboard-problem.md`.
3. The page: the pausable shader canvas in a browser, with its headless check
   (`pnpm page:check`). `typescript/page/README.md` is written for the owner:
   their `keys.ts` beside yours, what is the same and what moved, and what
   bringing it into `my-own-shadertoy` would take. [Their file][keys] is in
   the clone beside this repository; read it, and write nothing there.

   **Reviewed by the coordinator (2026-12-08, of `cd0dd6d`): accepted.** In
   a clean export `pnpm check` is clean, of `src/` and `page/`; `pnpm test`
   passes 63; and `pnpm page:check` passes 2, in Chromium with WebGPU on
   SwiftShader. The chord fault of stage 2 is mended, with its test. The
   README's account of the owner's app holds wherever I set it against
   their clone: `main.ts`'s three calls; `app.ts`'s `Command`, `State`,
   `update`, `view` and `initial`; `Zoom`'s `factor: 1.25`; their policy of
   the third use. `src/tea/` without its tests is 2,351 lines. Not checked
   by me: that it passes their `tsconfig.base.json`, which your unit 008
   records, and what it says of their milestones 0.3 and 0.4. One weakness:
   a frame source that keeps its pending request after a pause fails
   `browsing.test.ts` and passes `page:check`, which reads its count too
   late to see one stray frame.

Where the TypeScript and the Python differ in what they do, the Python is the
reference. A difference you cannot remove is a finding for the coordinator. A
fault in the Python or the spec is the finding worth most, and goes straight
to the session that mends it, `python-rationalize`: point it at your record
of the fault, at once, and do not work around it. The coordinator hears of
the mend from that session.

The Python still moves under you. You started at `7876410`, and its unit 063
landed minutes later, in `7876410..234ad32`: dense sources in two layers.
In `tea/core`, 22 lines: `Subscription.samples`, the sources a subscription
only samples; `Run.step`, the wire and every trace are as they were. In
`tea/host/`, a host refuses, as it is held, a subscription that could tell it
leaves out a dense source's events. The spec's "Events and sources" is
restated, and the unit's record has its old sentences beside the new:
`python/.claude/rationalize.kb/2026-12-08-063-dense-sources-in-two-layers.md`.
Then the wire changed, at `3cab9bb`: a class is written `{"Tick": null}` and
read back as the class, in three lines of `tea/record/wire.py` and the spec's
"The wire"; every trace that holds a subscription changed. Nothing else of
the Python's is in flight. One choice waits for the owner: one equality, as
written, in place of `==`
(`docs/dev/unruled.kb/02-may-a-program-carry-a-fraction.md`). If taken, it
changes `tea/core` and what a run refuses. When a trace changes, follow it,
and say in Decisions what it cost.

**Checks:** at the end of each stage, `pnpm check` and `pnpm test` pass, and
from stage 3 `pnpm page:check`. The checker is not silenced to get there.

**Scope (only these files):** `typescript/`, yours; this file's sections
below.

## Steps

- [x] Stage 1, the core and the record, checked by replay: units 001 to 004
      of the plan. `pnpm check` clean, `pnpm test` 39 passed, every trace
      under `spec/*/traces/` replayed with no divergence, and the table
      checked against the directory both ways.
- [x] Stage 2, the browser's host: units 005 and 006 of the plan.
      `src/tea/host/`, the Python's pump and host, and `browsing.ts`, the
      browser's world as its modules. `pnpm check` clean, `pnpm test` 62
      passed.
- [x] Stage 3, the page: units 007 and 008. `page/main.ts` runs `CANVAS` on
      the host; `page/README.md` is written for the owner beside their
      `keys.ts`.

## Decisions

- The plan is [`typescript/.claude/port.md`][port], its units in
  `typescript/.claude/port.kb/`. Written anew from the Python at `7876410`,
  not ported from the TypeScript of 2026-12-04, for the kernel's reason
  (D-019): the old one has routes and levels, which the Python does not.
- The reference moved to `3cab9bb` while the core was written. It cost 20
  lines of the core, made by hand (`Subscription.samples`), and none of the
  record, which was briefed on the new wire; no trace written before it was
  followed.
- A browser host learns which keys have a command from the program's own
  bindings, read as data: its key-down module is handed a predicate, and the
  page hands it `(key) => keymap(BINDINGS, key) !== null`. Inside the event, a
  key typed into an editable element is not given (the owner's `isEditable`,
  word for word), and the default is prevented for a key with a command, before
  the give. Every other key-down is given, as the program is given every
  key-down. A keymap that changes with the program's state would need it in
  the view, which is a change to the Python.
- `page/` leaves `pnpm check` during stages 1 and 2, as it imports the old
  `src/`; stage 3 rewrites it and puts it back.

## Open Questions

## Final report

Checks, at the commit that closes this unit: `pnpm check` clean (`src/` and
`page/`), `pnpm test` 63 passed (every trace under `spec/*/traces/`
replayed, no divergence), `pnpm page:check` 2 passed. No `any`, no cast; each
`@ts-expect-error` is a refusal, tested.

Where it lives: the route and each unit's record, `typescript/.claude/port.md`
and `port.kb/`; the binding and its differences from the Python,
`typescript/README.md`; the page for the owner, `typescript/page/README.md`.

Deviation: none from the brief. The coordinator's stage 2 fault (a chord taken
for its key) is mended in `browsing.ts`, its test seen failing first.

Findings sent: the Python's host facade omits `SyncPerformer` and `Read`
(`/.claude/postbox/from/typescript-port/2026-12-08-024-host-facade-gap.md`).

To remove or simplify: `typescript/.claude/port.kb/` once this is accepted
(the plan's close); `draw.ts`'s own adapter setup, once the page lives in
`my-own-shadertoy`; and the wire's byte-exact `dumps`, if no TypeScript trace
is ever compared to the Python's bytes.

[plan]: ../kernel-to-tea-bridge.md
[port]: ../../../../typescript/.claude/port.md
[keys]: ../../../../../my-own-shadertoy/apps/bukzor-shadertoy/src/pages/canvas/keys.ts
