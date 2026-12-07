---
managed-by: Skill(llm-subtask)
status: open
blocked-by:
  - python/.claude/rationalize.kb/2026-12-06-024-the-host-knows-no-program.md # same files; it regenerates the traces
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

## Decisions

## Open Questions

## Final report
