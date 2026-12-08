---
managed-by: Skill(llm-subtask)
status: open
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

## Decisions

## Open Questions

## Final report
