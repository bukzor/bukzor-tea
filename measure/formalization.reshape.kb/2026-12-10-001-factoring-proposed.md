---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - measure/formalization.reshape.kb/CLAUDE.md
  - measure/formalization.reshape.md
  - measure/formalization.md
  - measure/formalization.certification.d/tests/
  - measure/claims.md
  - measure/simpler.md
---

# The factoring, proposed: what the formalization rests on, and what could go

**Parent:** <https:../formalization.reshape.md> (unit 001, the only one so far)

## Problem Statement

`measure/formalization.md` is a ledger of 49 claims about a scorer for how
much a reader must work out to understand Python code; 22 of them are
certified by the tests beside it. Its owner cannot presently see its
structure: which few claims everything else rests on, which follow from
those, which are open decisions held as settings, which merely record a
quote or a plan, and which nothing needs. Your job is to find that structure
and propose it, in a document the owner can read and rule on.

The owner's priorities, which judge your proposal: minimality, correctness,
intelligibility. Their own gesture at the shape was "a very small core, then
building up ... in small layers", corrected at once to "i'd expect it's a
graph", and then: "actual terminology, organization entirely TBD -- do
what's best". So the words "core" and "layer" bind nothing. Find the
organization that serves the three priorities best, name its parts in the
plainest words that fit, and say why that organization and not the nearest
alternative.

What the proposal must let the owner do:

- see, on one page at its top, what the formalization is made of and what
  rests on what
- find any one of the 49 claims and learn what it is for, what it rests on,
  and whether a test certifies it
- rule, item by item, on each change you propose: a claim to cut, to merge
  with another, to restate as a consequence of others, to split, to move, or
  to rename. For each, what is gained, what it would cost
  (`measure/claims.md` and `measure/simpler.md` cite 22 of these labels;
  `simpler.md`'s FIXED_BUNDLE_PRICE is certified by FIXED_PRICE_KEEPS_MOVES
  and EMPTYING_MOVE_IS_MERGE), and how sure you are.
- see what is missing: a claim the others lean on that nothing states or
  tests, and a test whose claim says less than the test checks

Work from the claims and the tests themselves. A claim's place in the
present list is evidence of what its author meant, and the arrows (`<-`) are
motivation, never proof: check what a claim needs by reading it and its
test. Where the ledger and the tests disagree, report it.

Skills: `Skill(llm-claims)` for the notation, first. `Skill(formalize)` is
the posture for this work, its steps Stratify, Reduce and Elaborate above
all; read it, then write the result in plain English, which that skill does
not ask for and this unit does.

Decisions already made:

- Propose only. Do not edit `formalization.md` or the tests. The owner reads
  the proposal first, and another session's ledgers cite these labels.
- Do not add tools or dependencies. The project is plain Python and pytest
  by the owner's ruling (PLAIN_PYTHON, in the ledger).
- Whether to add new content to the formalization (judged pairs as data,
  weights as settings) is out of scope here. Note in one line anything your
  factoring shows about where such an addition would attach.

Questions to settle and report:

- Is there one natural organization, or two that trade off? If two, show
  both in brief and recommend one.
- Which of the 27 uncertified claims should gain a test, which are of a kind
  no test could certify, and which should go?

**Scope (only these files):**
`measure/formalization.factoring.md` (the proposal; new), this handoff file.

## Steps

## Decisions

## Open Questions

## Final report
