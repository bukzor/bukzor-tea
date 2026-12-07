---
managed-by: Skill(llm-subtask)
status: open
blocked-by:
  - python/.claude/rationalize.kb/2026-12-06-033-held-is-one-rule.md # same files
  - the owner's ruling: a second kind of module, and gated or ungated
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the owner's rulings, the last block especially
  - python/.claude/rationalize.kb/2026-12-06-032-fifth-review.md # findings 1, 2, 4, 5; Open Questions; the folds "trigger" and "Started"
  - trash/032/sampler/ # the probe
  - python/tea/host.py
  - python/tea/pump.py
  - python/tea/clock.py
  - python/tea/testing.py
  - spec/README.md
---

# The host does the sampling

**Parent:** [the plan](../rationalize.md) (thirty-fourth)

## Problem Statement

Unit 031 put the trigger for a dense source's readings in "the performer of
`Hold`", which in the Python is one method of the test driver. The fifth
review showed the cost: `Started` and every performer's result bypass it, so
a `Sampled` taken at a result gives a stale reading; a program's messages
depend on how its events were batched; three statements in the spec are
false; and every arena would rewrite the scan and have to know `Sampled`'s
fields.

The owner's analogy: the settings are declarative and "the engine implements
such things 'in hardware'". The engine is the host: every event passes its
one `give`. The review's probe (`trash/032/sampler/`) puts the sampling
there, with each dense source handed to the host as a function that reads
it.

TO BE COMPLETED from the owner's ruling before launch: whether a reader is
accepted as a second kind of module beside the performer; and whether the
host reads each dense source before every event, or only while a held
subscription names it.

Then: `Started` passes `give` like any event, so its exception and the
clock's start reading go, and pump rule 3's order is either tested or no
longer needed; the spec's three false statements are made true; the test
world's scan goes.

**Scope (only these files):** `python/**` except `.claude/` (this file
excepted); `spec/**`.

## Steps

## Decisions

## Open Questions

## Final report
