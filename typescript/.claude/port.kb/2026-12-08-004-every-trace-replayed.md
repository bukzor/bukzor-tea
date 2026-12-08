---
managed-by: Skill(llm-subtask)
status: open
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

## Decisions

## Open Questions

## Final report
