# Unit 020: record the cut into deliverables in the ledger

Protocol: `../driver-script.kb/CLAUDE.md`. Work in the main tree,
`measure2/`. Load `Skill(llm-claims-kb)` and `Skill(llm-design-kb)`
first. Other agents are working here at once: change only the ledger
`problem-solving-process.kb/` and `process-trust.md`; commit by explicit
path; push.

## What happened (2026-12-15, session 25182370)

The owner asked whether the trust concerns could be "unit tested" at
seams, then ruled:

> "i'd like to see a cut of 'deliverables' such that you can deliver and
> i can "kick the tires on" parts of the system while the rest is in flux
> / It would also help us "ratchet forward" on this, i'd hope. /
> packages/ might help there. perhaps."

The sitting proposed the cut below; the owner: "accepted. continue."
and: "you can also spawn opus/sonnet agents to be in charge of
sub-packages, where they're simple enough".

The cut (the sitting's draft, accepted by the owner as a direction; the
wording is the sitting's):

| # | Deliverable | Needs | Trust claim it carries |
|---|---|---|---|
| 1 | Box (`bin/boxed`) | nothing | T5 a run is confined |
| 2 | Record (schemas; `status`, `next`, `lint`) | nothing | what a record may say |
| 3 | Carry (what a run may add to the record) | 2 | T2 what holds stays held |
| 4 | Roles (one agent definition per action; `cases`) | 1, 3 | T1 held means holds (the acceptor) |
| 5 | Driver (order, stall, kill, cap, bill) | 2, 3; then 4 | T3, T4 |

The whole (a manager sitting on a real tree) is last.

Each deliverable has: a try-it page under `measure2/deliverables/`; tests
that import nothing downstream of it; and a "delivered" mark, set when an
agent that did not build it has attacked it and failed AND the owner has
tried it. After the mark it changes only with a failing case first. The
trust argument (`process-trust.md`) becomes one argument per deliverable,
delivered in order, in place of one at the end.

Packages: `packages/ratchet` is to be split so import direction enforces
the cut (`box`, `record`, `carry`, `drive`; roles stay agent files plus
cases), as a pure move with the suite unchanged as witness, after unit
016 merges. One agent may be put in charge of each simple package.

Also drafted by the sitting in the same exchange, not ruled on:

- T1 has three parts: the check passes when rerun (machinery, tested);
  the check tests the claim (the acceptor's judgement, the only place a
  silent wrong answer can still enter; measured thinly); the givens are
  true (upstream). So an acceptor corpus (about 20 planted-wrong and
  some right findings, false-accept and false-reject rates) joins the
  plan.
- The box is tested by a probe script with no model in it, in place of
  an attacker.
- The whole-tree run is a smoke test, not evidence.
- The trust argument shows records are honest; it does not show the
  process beats one session alone. That is shown by small real use
  (`design.kb/goals.kb/scale-follows-trust.md`).

## What to do

1. Find where in the ledger this belongs (most likely `design.kb/`'s
   components or deliverables rung, and
   `what-shows-the-process-trustworthy.md`). Write the claims: the
   owner's words quoted and marked `[!@bukzor] 2026-12-15, 25182370`,
   the sitting's marked `[!DRAFT]` and dated. Derive from held claims
   where you can and cite them; do not stipulate what a held claim
   already carries.
2. Amend `process-trust.md` only by adding a short dated section that
   points to the cut and lists the three plan changes above. Do not
   rewrite the plan.
3. Add a pointer in `design.md` "Re-entry" if a fresh sitting would
   otherwise miss the cut.
4. Run the ledger's checks (`llm-claims-kb-mentions`, `llm.kb-validate`,
   the acyclic check) and report their output.

## Bounds

No model calls beyond yourself. Do not read under `measure/`. Do not
touch `packages/`, `bin/`, `deliverables/`.

## Report

Append below: files written, check output, anything in the cut that
contradicts a held claim.

## Report (agent, 2026-12-15)

Files written:
- `problem-solving-process.kb/design.kb/architecture.kb/the-cut-into-deliverables.md`
  (DELIVERABLE_CUT, agent, todo; the owner's words quoted sensatim, the
  cut marked `[!DRAFT]`). The ledger has no deliverables rung (design.md
  dropped it), so the cut sits in architecture.
- `.../architecture.kb/what-the-trust-argument-does-not-show.md`
  (TRUST_SCOPE, open, holder agent): the unruled drafts (acceptor
  corpus, box probe, smoke test, not-shown-vs-one-session).
- `problem-solving-process.kb/design.md`: Re-entry item 6.
- `process-trust.md`: dated section "The cut into deliverables" before
  "Units", listing the plan changes; plan not rewritten.

Checks: `llm-claims-kb-mentions` 0 unresolved tokens; `llm.kb-validate`
108 files, 0 errors; `llm-claims-kb-graph` acyclic, 108 nodes, 229
edges, 3 components (two singletons, not examined for pre-existence).

Contradictions with held claims: none found. Notes: TRUST_SHOWN's held
plan names the cases suite as the evidence; the cut adds per-part
delivery on top, which TRUST_SHOWN does not exclude. The brief says
"three plan changes"; I read them as per-part argument, package split,
and the acceptor corpus plus box probe (smoke-test status folded in).
Did not edit TRUST_SHOWN. Section numbering in `process-trust.md` and
the claim ids T1..T5 were not touched; the table's trust claims cite
`process-trust.claims.md` by description, not label.
