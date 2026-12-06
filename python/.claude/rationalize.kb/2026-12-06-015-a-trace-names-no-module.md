---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/tea/wire.py # decode: `pydoc.locate(name)`
  - python/tea/monitor.py # Record.as_json, from_json, replay
  - python/monitor_test.py
  - python/.claude/rationalize.kb/2026-12-06-013-monitors.md # its first Open Question
---

# A trace names no module, and reading one imports nothing

**Parent:** [the plan](../rationalize.md) (fifteenth)

## Problem Statement

Unit 013 writes each dataclass in a record under its module and class name
(`"canvas.Running"`, `"tea.sampling.Sample"`), and reads a line back with
`pydoc.locate(name)`: it imports whatever module the data names and calls
whatever class it finds there. That is what `pickle` does, and it is the
owner's standing objection, from the start of this work: "I'm concerned about
our encoding of classes as names of classes. It smells a bit too much of
`pickle.dumps` to me." It also puts `tea`'s private module names, and Python's
module system, into a format the spec and other languages are meant to share.

Change it so that:

- A record's tag is the class's bare name: `{"Running": {...}}`.
- Reading takes, from the caller, the closed set of things a trace may hold,
  and builds nothing outside it. Nothing is imported or looked up by a name
  that came from data, except in that set. A name not in the set is an error
  that says which name.
- The caller states that set in the form that reads best where a trace is
  read (`monitor_test.py`): the record classes themselves, or the modules that
  define them. Judge by the line a reader sees, and by how hard it is to
  leave a class out by mistake. Two classes of one name in the set is an
  error when the set is given, not when a line is read.

Writing needs no set. Nothing else about monitors changes.

**Scope (only these files):** `python/tea/wire.py`, `python/tea/wire_test.py`,
`python/tea/monitor.py`, `python/monitor_test.py`, `python/tea/tea.py`, this file.

## Steps

- [x] tag is the class's bare name; `decode` takes the vocabulary
- [x] `wire.vocabulary(*modules)`, exported as `tea.vocabulary`; `Record.from_json(line, known)`
- [x] tests: bare tags, unknown name refused naming it, duplicate refused at construction

## Decisions

- The set is given as modules (`tea.vocabulary(canvas, browser, tea)`): a class
  added to a module is known at once, so none is left out by mistake, and the
  line names no class. Classes one by one would have to track every addition.
- A module's classes are all its dataclasses, imported ones included; the same
  class twice is fine, two classes of one name raise `ValueError` in
  `vocabulary`. `ask` and `canvas` each define a `View`, so a trace is read with
  its program's vocabulary, not one for both.
- An unknown name raises `ValueError` naming it; nothing is imported.

## Open Questions

- A bare tag cannot tell two same-named classes apart, so modules that clash
  cannot share one vocabulary. Accepted.
- Nested `monitoring` and `Monitor.name: str` remain from 013.

## Final report

Checks clean: pyright, ruff, format; pytest 16 passed. Mutation: removing the
name check fails a test. Wire: tags are bare (`{"Running": {...}}`);
`from_json` takes the vocabulary. `spec/` traces owe bare tags. README.md (not
mine to edit) could mention `vocabulary`.
