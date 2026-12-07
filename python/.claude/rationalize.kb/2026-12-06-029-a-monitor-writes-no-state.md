---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md
  - python/.claude/postbox/from/lean-vs-python/024-the-relation-and-what-a-monitor-writes.md # section 3: the ruling and its consequences
  - python/tea/monitor.py
  - python/tea/trace.py
  - python/tea/wire.py
  - python/traces.py
  - spec/README.md # "Monitors", "The wire", "Traces", "Replaying a trace", "What the formalization is owed"
---

# A monitor writes no state

**Parent:** [the plan](../rationalize.md) (twenty-ninth)

## Problem Statement

The owner's ruling, 2026-12-06, relayed by the session `lean-vs-python`:
"just define trace equality, for that particular purpose, as not including
internal state and/or modify that particular monitor to not write out state
in fact, perhaps monitors should never write out state." Then, to "monitors
never write state" with its consequences: "agreed."

Why: a record that holds the state binds every machine replayed against it to
the Python's representation of its state. A machine that behaves the same and
keeps its state differently (the Lean's canvas; anything the kernel has
minimized) would fail every record.

The consequences the relaying session put to the owner are in its note,
section 3; "agreed" covers them in substance, and the wording and the build
are this unit's. In short:

- A record holds no state. What `init`, `update`, `view` and `subscriptions`
  each record instead is yours to settle, by what a reader of a trace needs
  and what replay can check.
- `replay` threads a state of its own, from `init` through each recorded
  message, checking what was caused, shown and held at the state it has
  reached. Say what it reports at and after the first divergence.
- A trace is then a claim about a run, not about calls one by one: it holds
  of a caller that calls each function on the state the last `update` gave.
  The spec says so.
- The rule that a monitored machine's state is made of wire values goes, if
  nothing else needs it. Say what can now be monitored that could not be.
- A monitor on a part (the clock inside the canvas): its records are still
  that part's run. Check that replay of a part alone still means something,
  and say what.

The spec's sections named above, its obligations 2 and 3, and the three
traces follow in the same commits as the code they describe. Each commit
passes the checks. The record last, with what a record's JSON became.

**Scope (only these files):** `python/**` except `.claude/` (this file
excepted); `spec/**`.

## Steps

- [x] A test, red first: a trace of `Counter` replays against
      `Reference(Counter)`, which behaves the same and keeps its state
      otherwise. Red as the ruling predicts: replay handed the reference the
      recorded int, and could not even compare its mapping.
- [x] Records hold no state: `Began`, `Updated(message, caused)`,
      `Showed(view)`, `Held(subscriptions)`, each a dataclass.
- [x] `replay` threads its own state; `testing.given` compares messages and
      what they caused.
- [x] The spec's "Monitors", "The wire", "Traces", "Replaying a trace",
      obligations 2 and 3; the three traces regenerated. One commit with the
      code: "python 029: a monitor writes no state; replay threads its own".
- [x] This record.

## Decisions

- One class per function, not one `Record` with its state cut out: "every
  record has arguments, the call's arguments but the state" fails the reading
  test; `Updated(monitor, message, caused)` reads true. `Function` and
  `is_function` go.
- A record is written by the wire as any dataclass, so the four-key table
  goes. `from_json` reads the outer name from the record classes and the values
  from `known`, so a program's own class named `Held` cannot collide.
- `replay` checks every record, past the first divergence too: a divergence
  changes no state, and the messages are the trace's, so each later check is
  still "this machine, given these messages". Later ones may follow from the
  first, since the trace may hold results of causes this machine did not
  cause. Stopping at the first would hide a second, independent fault.
- `replay` calls the machine untyped (`method`, as before): the trace's
  message is `object`, and no check can narrow it to the machine's `Message`.
- `Began` resets the state; records before any `Began` are checked from the
  first state. No assertion that a trace starts with one.
- The relation's "in the same states" stays: `given` now compares messages
  and what they caused, and the states follow, the functions being pure.
- What can now be monitored and written that could not: any machine whose
  state is not wire values, `Reference(program)` among them (checked by hand:
  its records write, and replay against the bare program with no divergence).
- A part alone: the clock's records are each message the canvas handed it,
  and what it caused, showed and held; replayed alone it is checked as a
  function of those. The canvas calls it on its latest state, so the claim
  holds. Whether the canvas handed the right messages is the canvas's trace.

## Open Questions

- Obligation 2's "records hold no state" is true by construction, with no
  test. A Lean statement would be on the record type, not a test.

## Final report

Checks: pyright 0 errors, ruff clean, 39 passed (one new test). No deviation
from the brief.

The wire: a record is `{"<Kind>": {fields}}` as for any dataclass:
`{"Began": {"monitor": "asker"}}`,
`{"Updated": {"monitor": "asker", "message": {"Ask": {"n": 5}}, "caused": [...]}}`,
`{"Showed": {"monitor": "asker", "view": {"View": {"total": 0}}}}`,
`{"Held": {"monitor": "asker", "subscriptions": [{"Each": {"source": "Ask"}}]}}`.
The traces keep their line counts (23, 31, 23); no state appears in them.
Owed elsewhere: the Lean's trace reader and its canvas conformance, which can
now replay these traces against its own state.
