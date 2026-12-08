---
managed-by: Skill(llm-subtask)
status: done
blocked-by:
  - typescript/.claude/port.kb/2026-12-08-002-the-record.md
  - typescript/.claude/port.kb/2026-12-08-003-the-programs.md
required-reading:
  - typescript/.claude/port.kb/CLAUDE.md
  - typescript/.claude/port.md
  - typescript/.claude/port.kb/2026-12-08-001-the-core.md # Decisions, Open Questions, Final report
  - typescript/.claude/port.kb/2026-12-08-002-the-record.md # the same
  - typescript/.claude/port.kb/2026-12-08-003-the-programs.md # the same
  - typescript/src/tea/record/record.ts
  - trash/3cab9bb/spec/README.md # "Traces", and "A binding is checked by these traces when..."
  - trash/3cab9bb/python/traces.py # the table of traces: path, monitor, program, vocabulary
  - trash/3cab9bb/python/traces_test.py
  - trash/3cab9bb/python/run_trace_test.py
  - typescript/README.md # the design of 2026-12-04, which you replace
---

# Every trace replayed, and the README

**Parent:** [the plan](../port.md) (stage 1, the last unit)

## Problem Statement

`pnpm test` replays every trace under `/spec/*/traces/` exactly, against the
TypeScript's run of the program it records, and fails naming each divergence.
The table is the Python's `traces.py` less what writes a trace: for each, its
path, its monitor's name, its program and its vocabulary
(`src/traces.ts`), and the test beside it (`src/traces.test.ts`). Every
`*.jsonl` under `/spec/*/traces/` is in the table, and the test fails on one
that is not, so a trace the Python adds is not skipped silently. Read the
traces from `/spec/` in the working tree: they are the check, and a change to
one is followed, not hidden.

`run_trace_test.py` shows what replay catches of a run that is wrong. Port a
case of it only if it passes the plan's bar for tests.

Then rewrite `typescript/README.md` for the reader of the Python: the
layout, how to run the checks, and where the TypeScript differs from the Python
and why, from the three units' reports. It replaces the README of 2026-12-04
whole, its warning too. Set `package.json`'s scripts to what the README says
(drop `replay` if nothing earns it).

**Checks:** `pnpm check` and `pnpm test` pass, every trace replayed with no
divergence.

**Scope (only these files):** `typescript/src/traces.ts`,
`typescript/src/traces.test.ts`, any test ported from `run_trace_test.py`,
`typescript/README.md`, `typescript/package.json`'s scripts, and this file's
sections below.

## Steps

- [x] `src/traces.ts`, `src/traces.test.ts` (`e52480e`)
- [x] `README.md`, `package.json`'s scripts

## Decisions

- **`Trace` holds path, name, program, vocabulary**, and `divergences` replays
  `Monitor(name, Running(program))`, as the Python's. `path` is relative to
  `SPEC` (a `URL`), so it names its test case.
- **The table is checked against `globSync("*/traces/*.jsonl")`** under
  `spec/` in the working tree: both directions, one `deepEqual` of sorted paths.
- **Nothing of `run_trace_test.py` ported.** It shows the traces discriminate
  wrong runs, a property of the traces and replay the Python already holds;
  `trace.test.ts` holds that TypeScript's replay names a divergence. About 90
  lines for no break a trace would miss.
- **Nothing of `DescribePartsWhoseClassesShareABareName`**: it plays a script
  through a host, which stage 2 brings; 002's wire tests hold two classes of one
  name in places.
- **`page` and `page:check` dropped** with `replay`: `page/` imports
  `src/pump.ts` and the old `src/canvas.ts`, gone since 001, so both fail.
  The README says the page is rewritten after the host. Cheap to restore.

## Open Questions

None. No fault found in the Python or the spec.

## Final report

`pnpm check` clean; `pnpm test` 39 passed (8 this unit's: the listing, and
one replay per trace, all 7 with no divergence). Observed red by mutation
(scratch: `/trash/bridge-024/004/`): a row dropped from the table fails the
listing, naming the missing path; `HeldAgain` given the within-an-event trace
fails, naming each divergent `Held` and `Updated`.

Deviation: the page scripts dropped (Decisions). Results: `src/traces.ts`,
`src/traces.test.ts`, `README.md` (layout, checks, every difference the
three reports listed), `package.json`.

To simplify: `devDependencies` still hold `vite` and `playwright-core`, for the
page alone (outside my scope). The README links the working tree's
`python/README.md`, which may move ahead of `3cab9bb`.
