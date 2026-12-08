---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - typescript/.claude/port.kb/CLAUDE.md
  - typescript/.claude/port.md # "Decisions for every unit"
  - typescript/.claude/port.kb/2026-12-08-001-the-core.md # Decisions and Final report only
  - typescript/src/tea/core/core.ts
  - trash/3cab9bb/python/README.md # the layers; "To run a program, make it a host..."
  - trash/3cab9bb/spec/README.md # "The pump", "The host"
  - trash/3cab9bb/python/tea/host/ # every module; the tests for what a sentence leaves open
---

# `src/tea/host/`: the pump and the host

**Parent:** [the plan](../port.md) (stage 2, the first unit)

## Problem Statement

Write `typescript/src/tea/host/` anew as the TypeScript of the Python's
`tea/host/` at `3cab9bb`: `pump.ts` (`Pump`, `Failed`), `hosting.ts` (`Host`,
`Performer`, `SyncPerformer`, `Performs`, `PerformsAndReads`, `Read`, and the
refusal of a subscription the host cannot serve, which the Python's unit 063
added), `testing.ts` (a test's world and `run`, `play`, `given`), `fixtures.ts`
(the doubler), the facade `host.ts`, and the edges to the layers beneath
(`core.ts`, `record.ts` if it names the record), as the Python cuts them.

The consumer is unit 006, the browser's world: modules of `Hold` that start
and stop a browser's sources (key-downs, frames), a sync module of `Read` that
reads the clock, and a module of `Show` that draws, all made with your
`Performer` and `SyncPerformer` and handed to your `Host` beside a program's
`Running`. Then stage 3's page, which makes that host for the canvas. Shape the
interface for that reader: the page's `main.ts` is what the owner reads.

The host here runs synchronously, as the Python's does: a give appends, reads
and drains before it returns. A browser's events arrive on one thread, so the
Python's guard against a drain within a drain is enough, and no microtask is
needed. If you find a reason it is not, say so in Decisions.

The pump is checked by no trace, so its tests carry it: port those of the
Python's `pump_test.py` and `hosting_test.py` that pass the plan's bar (rule 3
before rule 4, failing at a whole event and staying failed, a cause no module
performs, the world handed only what the pump causes, a reading in a place
refused, the host's refusal of a subscription it cannot serve). What the Python
checks with its type checker (`test_host_refused.py`) is a
`@ts-expect-error` line here, where TypeScript can say it.

**Checks:** `pnpm check` and `pnpm test` pass.

**Scope (only these files):** `typescript/src/tea/host/`, and this file's
sections below. If the core lacks something the host needs, say so and stop;
do not edit `src/tea/core/`.

## Steps

- [x] `pump.ts`, `hosting.ts`, the edges, `fixtures.ts`, `testing.ts`, `host.ts`.
- [x] `pump.test.ts`, `hosting.test.ts`, the checker's refusals.

## Decisions

- **Synchronous, as the Python's.** A give appends, reads and drains before it
  returns; a give from within a drain appends and returns. No reason found for
  a microtask: a browser's listeners and frame callbacks run on one thread.
- **`Performers`, the sum; `Performer` and `SyncPerformer`, one module each,
  below it.** Python makes `p + q` past the constructor (`__new__`); TypeScript
  cannot without `Object.create`, which is `any`. So `plus` returns a
  `Performers`, `NOBODY` is one, and `Performer` refuses `Read` without asking
  whether it is a `SyncPerformer`. `new Performer(Show<View>, show)` is
  Python's `Performer[Show[View]](Show, show)`.
- **`Read` carries a private brand** (`declare private readonly read: never`):
  with no fields it admitted every value, so any world with a reader passed as
  a performer of `Hold` and `Show`. Unlike the plan's "no brand" for programs,
  it is the host's own class; erased at run time, so `equal` and `repr` never
  see it. Shown by a refused line, observed to pass without the brand.
- **`run` and `play` take the program's performer always**, `NOBODY` if it
  causes nothing. A default of `NOBODY` is no `Performs<Caused>` for every
  `Caused`, and an overload for `never` needs a cast in its body.
- **`NoInfer`** on the host's performers: their types are taken from
  `running`, so a refusal lands on the performer that fails, not on `running`.
- `Performs.perform` and `PerformsAndReads.ask` are methods, as in Python:
  a property's strict comparison refused nothing more (mutant observed).
- `Failed`'s first error is its `cause` (ES2022), Python's `__cause__`.

## Open Questions

- **A gap in the Python's facade:** `tea/host/host.py` exports neither
  `SyncPerformer` nor `Read`, yet `python/README.md` tells a reader to add
  `SyncPerformer(Read, read)`. `host.ts` exports both, with `Failed`,
  `Performers` and `PerformsAndReads`, as unit 006 and the page need them.

## Final report

`pnpm check` clean; `pnpm test` of `src/tea/host/` passes 18 (8 pump, 10
host). Each test observed failing under a mutation of what it guards (14
mutants, all killed: `/trash/bridge-024/005/mutate.py`); each `@ts-expect-error`
line observed refused for its own reason. Ported: rule 3 before 4; failing at
a whole event (both kinds) and staying failed (`Failed`'s cause; nothing read
or queued); an event no value; a result held at its turn (the one use of
`given`); a reading before every event; a placed cause's results placed;
`Read` refused of a plain performer; a cause no module performs; the world
handed only the pump's; a reading in a place; `DescribeWhatAHostCannotServe`
but "refuses nothing with no dense source". Refused by the checker: every line
of `test_host_refused.py` but two TypeScript cannot say (an event with a field
not `readonly`; a class given for its instance, which the pump refuses), and
one more, a world of a reader that does not show.

For `typescript/README.md`: `Performers` and `.plus` (Python's `Performer` and
`+`); `run`/`play` take `NOBODY` explicitly; `Read`'s brand; `Failed.cause`;
`World`'s `hold`, `show`, `read` are arrow properties, so they can be handed
unbound; camelCase (`refuseIfFailed`, `refuseUnserved`, `syncModules`).
To simplify: the host's `dense` holds `Function`, as a reading's
`constructor` is no `Class`; nothing else I would remove.
