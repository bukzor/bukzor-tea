---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - process-cases.kb/CLAUDE.md
  - driver-script.kb/CLAUDE.md
  - problem-solving-process.kb/design.md
  - process-cases.md
  - process-trials.md
  - process-trials.kb/round-1.md
  - process-trials.kb/blind-readings-2.md
  - process-trials.kb/what-the-failures-share.md
  - process-trials.kb/2026-12-13-000-the-set.md
---

# The ledger catches up with the day

**Parent:** [the plan](../process-cases.md)

## Problem Statement

The claim ledger `problem-solving-process.kb/` is where the design
lives, and it is a day behind: what the rounds and the review showed,
and several rulings of the owner, are only in plans, briefs and
commit messages. Bring it up to date. Load `Skill(llm-claims-kb)`
first and follow the ledger's own conventions (read its `design.md`
and a few claims of each standing before writing).

File, each in its home, one claim per file, amending an existing claim
where one already covers the matter:

- `architecture.kb/what-shows-the-process-trustworthy.md` (open): its
  draft definition (a fixed set of whole problems run end to end) is
  superseded by the owner's ruling quoted at the top of
  `process-cases.md`. Rewrite it to what that plan says, keep the old
  definition as the answer that lost with why (the rounds: what they
  cost, what they found, that every finding was in one part), and
  leave it `open` on what is still undecided: what rate k of N is
  enough, and when a whole-tree round is still owed.
- The owner's rulings of 2026-12-13, each quoted exactly from where it
  is recorded, as `standing: user`:
  record format ("all freeform strings use block notation, the
  trailing |"; "i'd never recommend >-. and i'd not encourage
  conditional behavior"; in `driver-script.kb/2026-12-13-006-*.md`);
  the half budget (already in `requirements.kb/bounded-work.md`; link,
  do not copy); the box ("yes only bind the needed files"; "As long as
  the error is early and clear (and we judge it 'unlikely' a priori),
  it's fine."; in `process-cases.kb/2026-12-13-001-the-box.md`);
  forethought ("a design round that looks at all the prior failures
  and tries to find common cause ..."; in
  `process-trials.kb/2026-12-13-006-*.md`).
- The review's four causes, as `standing: open` claims of the agent
  (`[!DRAFT]`), each linking the finding for its evidence and naming
  the unit that acts on it if one exists
  (`driver-script.kb/2026-12-13-007-*.md`, the box, the harness).
- From the first set's builder (its Open Questions) and round 1: the
  gaps that are still true and not covered by the above, each as an
  open claim or as an amendment: no state for "unanswerable from its
  givens"; answers are worked in slug order and the rest stay
  `proposed` once one holds (REFUTATION_FIRST unserved); sub-questions
  get no need record; the roles name `questions/CLAUDE.md` whatever
  tree they run on.
- What the headless managers showed, in
  `architecture.kb/the-driver-is-a-program.md` and
  `architecture.kb/spend-counts-every-party.md`: a headless manager
  drove a stretch for $0.21 on Sonnet and $0.014 on Haiku and handled
  stops as briefed; the design sitting and its sub-agents were about
  85% of $31.63 since 12:36 (the review's figure; cite it).
- `design.md`, "Re-entry": point at `process-cases.md` as the work in
  flight, in the fewest words.

Decided for this unit:

- Owner's words only as exact quotes, found by grep where they are
  recorded; never paraphrased into their voice. Everything else is
  `[!DRAFT]` agent-authored 2026-12-13, 25182370.
- A claim states one thing and links its evidence; it does not retell
  the day. Prefer amending to adding. Report the count of files added
  and amended.
- Finish by running the ledger's integrity tools if they run
  (`llm-claims-kb-mentions`, the graph); report what they say. If one
  crashes on a file outside this ledger, say so and go on.

**Scope (only these paths):** `problem-solving-process.kb/` and this
file.

## Steps

## Decisions

## Open Questions

## Final report
