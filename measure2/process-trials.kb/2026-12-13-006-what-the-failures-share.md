---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - process-trials.kb/CLAUDE.md
  - driver-script.kb/CLAUDE.md
  - problem-solving-process.kb/design.md
  - problem-solving-process.kb/design.kb/background.kb/measure-did-not-ratchet.md
  - driver-script.md
  - process-trials.md
  - process-trials.kb/round-1.md
---

# What the failures so far share

**Parent:** [the plan](../process-trials.md)

## Problem Statement

Since the driver became a script on 2026-12-13, every stretch of driven
runs has ended on a failure nobody foresaw, each fixed by its own unit
within the hour. The owner asks for forethought before further rounds:
([!@bukzor] 2026-12-13) "a design round that looks at all the prior
failures and tries to find common cause, tries to suss out similar-ish
problems before further rounds. iteration is good, but sometimes
forethought can repay itself, especially when we have newfound
experience."

Write `process-trials.kb/what-the-failures-share.md`, a finding that
reads alone:

1. **The failures, each once.** Every stop, miss, wrong build and
   corrected ruling since the driver became a script, from the record:
   every handoff file in `driver-script.kb/` and `process-trials.kb/`
   (briefs, Decisions, Open Questions, Final reports), `round-1.md`,
   the Stops tables, `git log` of `measure2/` for the day, and the
   claims in `problem-solving-process.kb/design.kb/` that carry a
   `verdict:`. Include failures of the trials themselves (a trap that
   did not tempt), of the driving parties (a manager that lost a stop
   line), and of the design sitting (a rule that was overfit, a gate
   built on a misreading). For each: what happened, what it cost
   (dollars and whether it took the owner's attention), how it was
   fixed, and whether the fix removed the cause or caught the symptom.
2. **Common causes.** Group them by cause, not by where they surfaced.
   A cause is worth naming only if it explains two or more failures and
   predicts one that has not happened. Say which failures no cause
   explains.
3. **What has not failed yet but will.** For each cause, walk the
   process as it stands (the role definitions, `questions/CLAUDE.md`,
   the schemas, `ratchet`'s lint, derive and drive, the tripwire
   register, the driving procedure, the manager's definition) and name
   the concrete next failures it predicts: which run or party, doing
   what, hits which rule. Check each prediction against the code or
   text before you write it; drop what you cannot ground. Mark which
   you verified by running something (on a tree of your own under
   repo-root `trash/`, no model launches) and which by reading.
4. **What to change, ranked.** For each cause, the smallest change that
   removes it, preferring a change that deletes a rule, a format or a
   step over one that adds a check. For each: cost to build, cost per
   run, which predicted failures it removes, and what it would cost to
   be wrong. Say also where iteration is the cheaper course: failures
   that cost cents and are caught, where forethought would cost more
   than the next occurrence.

Decided for this unit:

- Change nothing but the finding and this file. Units 006 (in
  `driver-script.kb/`) and 005 (here) are in flight; read their briefs
  as part of the record, and count what they already fix.
- Evidence before conclusions; every failure cites the file or commit
  message it comes from. Where the record is silent, say so and do not
  guess.
- Nothing in the design is out of bounds as a cause: not the record
  formats, the tools, the roles, the parties, the trials, or this
  brief. The design sitting wrote most of it and is not the judge of
  its own work here. (An earlier wording of this bullet listed
  candidate causes; disregard that list, it was the sitting's own
  guess and no boundary.)

**Scope (only these paths):** `process-trials.kb/what-the-failures-share.md`
and this file.

## Steps

## Decisions

## Open Questions

## Final report
