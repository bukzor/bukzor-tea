---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # "From the reconciled account"; "Vetoable, not waiting", item 24
  - python/.claude/rationalize.kb/2026-12-08-062-a-run-witnessed-by-its-trace.md # its record; its tree is trash/062/W, built on 14428e1
  - python/.claude/rationalize.kb/2026-12-08-066-the-row-landed.md # its Final report: what HEAD is now
  - python/docs/dev/claims.kb/design/architecture/every-binding-replays-the-traces.md
  - python/docs/dev/claims.kb/design/architecture/a-monitor-is-placed-explicitly.md
  - python/README.md
  - spec/README.md
---

# A run witnessed by its trace: landed

**Parent:** [the plan](../rationalize.md) (sixty-seventh)

## Problem Statement

Unit 062 probed it: `Running(program)` is the run as a tea machine, so
`Monitor` and `replay` take it unchanged, and a trace of it records each
event a run is given with each call's output. Land that form (its `W/`) in
the real tree. `W/` was built on `14428e1`; since then unit 066 made places
indexes and renamed `Par`, so this is a port by hand onto `HEAD`, not a
copy. Commit in steps a reviewer reads apart: the library; the traces
regenerated and the spec; the docs.

Decided, do not reopen:

- The traces under `spec/` are of a monitor of the run, and those of a
  program's monitor go: one kind of trace in the spec. Monitoring a part
  stays a library feature, tested in `tea/`.
- No script format, and no record of `Changes`: a host and a pump are not
  checked by replay. The spec says so in one sentence, as what a binding's
  host is not yet checked against.

Two things 062 left that this unit settles by building:

1. "Events in no place are read in the top vocabulary, so parts' event
   classes of one bare name cannot share a run trace." After 066 a
   vocabulary names its parts' vocabularies by index. Find out whether an
   event in no place can be read by trying each part's vocabulary that
   holds its name, refusing only a real ambiguity, with a message; or state
   the limit in the spec and test the refusal. Take the plainer.
2. 062 found that no trace under `spec/` catches a subscription's machine
   that is not reset when its subscription is dropped and taken up again.
   Add one script to an existing example's traces that does (the canvas,
   or the fixture's `Poke` promoted), so that a binding's run is checked
   on it.

Then make true again what names the old form: `python/README.md`, the
plan's acceptance criterion 5, the two ledger claims above (drop nothing
from `every-binding-replays-the-traces.md` but say what a binding now
implements to be checked: the run, the wire and replay, no pump or host),
and an item on
`python/.claude/todo.kb/2026-12-06-000-The-formalization-follows-the-Python.md`
for what the TypeScript port, the Lean and the ledger now owe.

Report the scorer before and after, the trace lines by file, and each spec
sentence changed, old beside new.

**Scope (only these files):** this file; `python/**` except
`.claude/rationalize.md`'s sections other than "Acceptance criteria";
`spec/**`.

## Steps

## Decisions

## Open Questions

## Final report
