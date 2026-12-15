---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - process-cases.kb/CLAUDE.md
  - driver-script.kb/CLAUDE.md
  - problem-solving-process.kb/design.md
  - problem-solving-process.kb/design.kb/architecture.kb/what-shows-the-process-trustworthy.md
  - process-cases.md
  - process-trials.kb/what-the-failures-share.md
---

# A plan to close the trust question

**Parent:** [the plan](../process-cases.md)

## Problem Statement

The owner will not put the real problem back through the process in
`problem-solving-process.kb/` until the process is shown trustworthy.
What shows it is theirs to judge, and they have said what would
convince them:

> [!@bukzor] 2026-12-15: "You need to devise arguments from evidence
> that convince me. Something along the lines of: Show that you've
> done your best to prove it untrustworthy and failed."

Write the plan that gets from today's state to that argument, laid
before the owner, at the least cost. The plan is the deliverable; you
build none of it.

The plan must answer, in whatever shape serves:

- What "trustworthy" has to mean here for the owner to act on it:
  which claims, about which parts or the whole, the argument must
  carry. Derive this from the ledger's goals and requirements and from
  what the owner has said, not from what is easy to test.
- What a best effort to prove it untrustworthy consists of, and how a
  reader can tell that it was a best effort and not a show of one. An
  attack designed by the party that built the thing is weak evidence;
  say how the plan deals with that.
- What the owner reads at the end: its form, its length, and what in
  it they can check for themselves in minutes.
- What happens to an attack that succeeds: the order of fix, re-attack
  and what earlier results it voids.
- When the effort stops: both the stop that says "argued" and the stop
  that says "this is not converging". The owner has ruled that failing
  to converge is itself a failure.
- The units of work, in order, each small enough for one sub-agent,
  with the cheapest model that can do it, an estimate of its cost, and
  what it waits on.

## Constraints

These are the owner's, from this work's record; the ledger and
`process-cases.md` quote them.

- Costs, dearest first: the owner's time, Fable quota, other Claude
  quota. The owner asked that every proposal for more process be
  weighed against its cost, theirs included.
- Evidence comes from problems made for the purpose, not from the real
  problem.
- Subsystems are tried by synthetic cases; no design in which one
  iteration necessarily waits minutes. `uv run cases` is the
  instrument that exists; say where it is not enough and what the
  least addition is.
- The process is changed only on evidence, as a claim in the ledger.

## State you start from

Read it from disk; this brief names no candidate weaknesses on
purpose, so that you find your own. The record is: the ledger
(`standing: open` claims are the admitted gaps), `process-trials.kb/`
(two end-to-end rounds, a review of every failure so far, blind
readings), `process-cases.kb/` (the harness, the box, the deletions,
and unit 003, which is in flight: do not wait for it, plan around
either outcome), `cases/`, and `git log -40 -- .`.

Another agent is building in `packages/ratchet/`, `cases/` and
`bin/boxed` now. Read there; change nothing.

Never read anything under `measure/`.

**Scope (only these paths):** a new file `process-trust.md` beside
`process-cases.md` (the plan), and this file.

## Steps

- [x] Required reading; the ledger's goals, requirements, open claims and
      verdicts; trials, failures review, blind readings, cases units, `cases`.
- [x] Placed against the owner's goals (`~/.claude/user-intent.md`: new
      levels of means on stalled ones); the plan carries caps for that.
- [x] Wrote `process-trust.md`.

## Decisions

- Trust is defined at the first scale of the real problem: the owner acts on
  it there (SCALE_FOLLOWS_TRUST). That ranks the claims by what a failure
  costs, as S1 (silent, compounding) and S2 (visible waste).
- Best effort is measured, not asserted: independent attackers with an
  overlap estimate, sealed seeded defects, and a held-out half. Historical
  reverts are the headline seeds. Fresh mutants share their authors' blind
  spots with the attackers, and real past defects do not.
- Attackers are kept from the failure history, so that rediscovering it is
  part of the measurement and not handed to them.
- One whole-tree round, at the end and not iterated: the only attack on
  composition across turns. Set 2 already has its expectations committed.
- No model is on Fable. Opus does attack and seed design, Sonnet runs and
  tabulates.
- Instrument additions: none required. Conditional ones: transcript path to
  `check` (if 003 step 4 does not land); a manager case kind (if attacked).

## Open Questions

- The bars (0 of 20 for S1, 75% of the fresh seeds, three rounds, $120) are
  my commitments. The owner may set them otherwise before unit 0.
- The attackers are Claude models, as the builders are, so blind spots
  shared across models are uncovered. Only the owner's optional attack
  reaches them.

## Final report

Deliverable: `process-trust.md`. Nothing built, no model launched, no checks
needed (no code touched). Deviations: none.
