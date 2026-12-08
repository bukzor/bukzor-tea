# `typescript/` follows the Python

The session `typescript-port`'s plan for its brief,
`024` (in git: `git show 006367e:docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/2026-12-08-024-typescript-follows-the-python.md`): a TypeScript binding the Python's traces check, a browser host,
and the canvas page the owner reads beside their `keys.ts`. The brief holds the
goal, the checks and what each stage owes; this file holds the route.

Closed 2026-12-08, every unit accepted and the brief received by the
coordinator: `e8874fd^..cd0dd6d`. The units' briefs and records are in
`git log -- typescript/.claude/port.kb/`.

> [!DRAFT] agent-authored 2026-12-08 by `typescript-port`, vetoable.

## Decisions for every unit

- Written anew from the Python at `3cab9bb` (`/trash/3cab9bb/python/`), not
  ported from the TypeScript of 2026-12-04, whose routes and levels the Python
  no longer has (the kernel session's reason, its D-019). The old `src/` and
  `test/` stay in git.
- The layout is the Python's, so a reader holds one beside the other:
  `src/tea/core/`, `src/tea/record/`, each with one facade named for it
  (`core.ts`, `record.ts`); `src/tea/tea.ts`, what a program is written with;
  the programs in `src/`; each module's test beside it, `x.test.ts`.
  `typescript/README.md` says where the TypeScript differs and why.
- A value is an instance of a class with `readonly` fields, or a primitive, or
  a readonly array of values. There is one equality, structural: the same class
  and equal fields, arrays as sequences, primitives by `===`. It is the wire's
  `same` (so `true` is not `1`), the one the Python's probe 064 leans toward.
  The run keys machines by a value's canonical key, a string.
  As built, the core's `equal` is the Python's `==` (it tells two classes of
  one name apart and admits a fraction) and the wire's `same` is its own, as in
  the Python; whether to have one is open (the account's EQUALITIES, `/docs/dev/formalization.kb/from-the-intent.md`).
- A class of events is its constructor, tested by `instanceof`; a class's
  bare name is `constructor.name`.
- The checker compares classes by shape, where pyright compares by name: a
  message class with no fields admits any value. No program carries a brand
  to make its classes nominal; replay catches a wrong class at run time, and
  the README states the difference. Cheap to reverse.
- The traces are the Python's: replayed, never written or edited.

## Route

Stage 1, the core and the record, checked by replay:

- [x] [001](port.kb/2026-12-08-001-the-core.md): `src/tea/core/`, the
      Python's `tea/core/` anew; the old `src/` and `test/` removed. Written
      at `7876410`; the coordinator brought it to `3cab9bb`
      (`Subscription.samples`, `Hold`'s sentence).
- [x] [002](port.kb/2026-12-08-002-the-record.md): `src/tea/record/`, the
      wire, the monitor and replay. After 001, beside 003.
- [x] [003](port.kb/2026-12-08-003-the-programs.md): the programs the traces
      are of. After 001, beside 002.
- [x] [004](port.kb/2026-12-08-004-every-trace-replayed.md): `pnpm test`
      replays every trace under `spec/*/traces/`; the README. After 002, 003.

Stage 2, the browser's host:

- [x] [005](port.kb/2026-12-08-005-the-pump-and-the-host.md): `src/tea/host/`,
      the pump and the host, from the Python's `tea/host/`. Beside 004.
- [x] [006](port.kb/2026-12-08-006-the-browsers-world.md): the browser's
      world as the host's modules; which keys have a command is the program's
      bindings, read as data. After 005.

Stage 3, the page:

- [x] [007](port.kb/2026-12-08-007-the-page.md): `page/` runs `CANVAS` on the
      host, with the browser's world; `pnpm page:check` asserts it headless.
- [x] [008](port.kb/2026-12-08-008-the-page-for-its-owner.md):
      `page/README.md`, for the owner beside their `keys.ts`; and
      `typescript/README.md` brought up to stages 2 and 3. After 007.

Declined, of the coordinator's review of stage 1: the Python's two cases of a
sample dropped and taken up again within an event, in `run.test.ts`. The trace
`held-again-within-an-event.jsonl` already fails, naming the record, when
that rule breaks; a test would add only a faster pointer to the cause.

