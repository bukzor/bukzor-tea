---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the owner's rulings; "For the owner"
  - python/.claude/todo.kb/2026-12-06-000-The-formalization-follows-the-Python.md # what changed, and what each change touches
  - spec/README.md
  - spec/ask/README.md
  - spec/canvas/README.md
  - spec/trace.schema.json
  - spec/validate-trace.py
  - python/README.md
  - python/tea/ # all of it: the reference the spec now follows
  - python/ask.py
  - python/canvas.py
  - CLAUDE.md # the repository's, for who writes where
---

# The spec, retconned to the Python

**Parent:** [the plan](../rationalize.md) (twenty-fifth)

## Problem Statement

The owner, 2026-12-06: "let's update, retcon the spec. it will be useful for
formalization handoff? and the old spec is in version control history."

`spec/` still states the design of 2026-12-04: `Dispatch`, arrivals, a level
input, replies with tags, a loop state that records unanswered commands. The
Python has since been reshaped into the reference, and the formalization (the
Lean, the ledger) will be updated from it. The spec is the plain statement
between the two: what a formalizer reads first.

Rewrite `spec/` so that it states the design the Python now holds, as if it
had always been so.

- **A retcon, not a changelog.** No "formerly", no account of what was
  removed. History is in git. A blockquote that records a ruling stays only
  if the ruling is still in force and still says something the text beside it
  does not; list in your Final report each one you dropped, with a line of
  why, so the owner can restore any.
- **In the owner's terms.** A mealy machine and a tea machine; an event; a
  source; a subscription; what a program causes; a monitor and its record;
  the reference and the fast pump, and the relation between them with its
  premise. Take each term from where the Python defines it, and define each
  once, in the order a reader needs them.
- **The reading test applies to prose too.** Each sentence a plain statement
  a reader can check against the Python. Where the spec shows code, it is the
  Python's own signatures, not a paraphrase that can drift: prefer naming the
  file to copying it.
- **The traces.** The ten under `spec/*/traces/` are in a format nothing
  reads. Replace them with the records of a monitor on each program's
  scripted run, regenerated from the Python by a command the spec names, and
  bring `trace.schema.json` and `validate-trace.py` to that format, or delete
  either if nothing needs it. A test that the traces on disk are what the
  Python gives belongs with them.
- **What the spec owes the formalization.** Where the Python holds only a
  test for something that wants a proof (the relation; that a monitor changes
  nothing; that a replayed trace gives its outputs), say so in one place, as
  the statements to be proven.
- **Where the Python and a ruling disagree, or the Python is silent,** do not
  invent: name it under Open Questions.

Units 022, 023 and 026 have landed since this brief was written; their
handoff files' Final reports each say what `spec/` owes (a host is handed
sources; `Read` is only the pump's; the reference in `tea/reference.py` and
the premises of its relation; `Time` as a stream a host gives some readings
of; `tea.Started`, and no `start(program)`). Read those three reports.

`spec/README.md` has a two-line uncommitted edit by another session, to a
sentence this rewrite replaces; your commit of that file takes it with it.
Touch nothing under `docs/`. The ledger's claim names may be cited; whether a
claim still holds is the coordinator's to say, not the spec's.

**Scope (only these files):** `spec/**`; in `python/`, only what regenerating
and testing the traces needs; this file.

## Steps

- [x] The traces: `python/traces.py` writes them, `python/traces_test.py`
      checks them; the old ten, the schema and the validator go.
- [x] `spec/README.md` rewritten.
- [x] `spec/ask/README.md`, `spec/canvas/README.md` rewritten.

## Decisions

- A trace is a monitor's records on a pump run by the test host, not on bare
  `step` calls: it shows what the pump gives. Scripts are the tests' own
  (`RUN_PAUSE_STEP`, `KEY_AND_FRAME_TOGETHER`; the asker's run named
  `ASKED_TWICE` in `ask_test.py`). One monitor per program; the clock's
  records are left out.
- The generator is `python/traces.py`, its test beside it, not in `spec/`:
  pytest and the imports live in `python/`. It imports test modules (the
  test `Host`, the scripts, the vocabularies), as nothing else holds them.
- `trace.schema.json` and `validate-trace.py` deleted: nothing reads the
  format they check, and the traces are checked by equality with what the
  Python writes. The format is stated once, in the spec, naming `wire.py`.
- Kept the section names and the pump's rule numbers that `loop.py`,
  `machine.py` and `pump.py` cite, so no docstring changes.
- Dropped as uncheckable against the Python: the canvas page's page host
  (`keys.ts`, `requestAnimationFrame`, `time / 1000`); the loop as the
  kernel's `Machine`; which ledger runtime rules hold (the coordinator's).

## Open Questions

- Integer range: the old spec bounded an integer to `2**53 - 1` for Lean and
  TypeScript; the Python writes any `int`. Silent, so the spec says nothing.
- Nesting: the 2026-12-04 ruling on routes said a nested path is a sequence
  of names the wiring adds. Machines compose by hand, and `vocabulary`
  rejects two classes of one name; the Python is silent on nesting.
- The host: the spec describes only the test `Host` (`pump_test.py`); unit
  024 is unbuilt. If a host leaves the tests, `traces.py` follows it.

## Final report

Three commits; the checks pass on each (pyright 0, ruff, format, 38 tests:
32 kept, 6 new trace cases, each assertion seen red by a result edited on disk
and an emptied file). The wire is unchanged; three traces replace ten.

**Blockquotes dropped** (the one kept: whole numbers bind only traces):

1. "`init` does not guess", given the level-input: there is none; a program
   wanting the time at the start can hold `Sampled(Time, at=Started)`.
2. A route is the name of a kind of message: there are no routes; an event's
   class is its kind. Its nesting half is under Open Questions.
3. `subscriptions` defines where messages come from: the text states it.
4. A program is a frozen dataclass with a checked interface, no bare
   `str`/`dict`: the first is in the text; the rest binds the Python's code
   and is in `rationalize.kb/CLAUDE.md`.
5. Remove removable types, `Dispatch` goes: carried out.
6. `None` is not an arrival (a DRAFT): there are no arrivals.
7. The canvas page restated as `canvas.py` has it: carried out.

**Owed elsewhere.** `typescript/`: its replay reads the old format, and now
fails on the three new traces (`pnpm test`: 4 of its cases); `data.ts` and
`replay.ts` cite the deleted validator and schema.
