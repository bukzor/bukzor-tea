---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - ./CLAUDE.md
  - ../SPEC.md
  - ../design-space-exploration.md
---

# `results-kb-design`: which collections should hold what the spikes found?

**Parent:** <https:../design-space-exploration.md> (wave 3)

## Problem Statement

Eleven spikes have reported, each in `spikes/<slug>/README.md`. Those READMEs
are organized by who looked, not by what was learned: one decision (say, how a
reply is routed back to a message) has evidence in six of them, and several
contradict the plan's hypotheses or each other. The user has asked for the
results to be built up as `.kb/` collections under `docs/dev/`, and noted that
the first problem is deciding which and how many collections are needed to
classify everything worth persisting. That design is this unit. Populating the
collections in bulk is a later wave, briefed from what you produce.

Who consumes it: the user, who will rule on the open decisions by editing
files in place, and who reads with no memory of the spikes' vocabulary; and
later agents, who will implement the library in TypeScript and in Python and
need to find what is settled, what is open, and what evidence bears on each.

Load `Skill(llm-kb)` first and follow its procedure for creating a collection
(enumerate and categorize before writing). Then weigh the more specific
skills, each of which claims part of this ground, and adopt one only where its
shape fits what is actually here: `Skill(llm-design-kb)` (a design record as a
claim ledger, including decisions with the options they beat),
`Skill(llm-claims-kb)` (a claim ledger kept as files),
`Skill(llm-discourse-graph)` (questions, claims, sources as linked
collections). Say which you adopted, which you declined, and why.

What the coordinator already sees in the material, as a starting inventory
and not a ruling; the enumeration is yours to do properly from the READMEs:

- Decisions with candidate answers: the spec's D1 to D4, and new ones the
  spikes raised (whether equal subscriptions on different routes share one
  source; where long-lived resources live; whether drawing is a command or
  the render callback; what a throw does; whether dispatch is synchronous;
  the message envelope the core dictates; how the line budget is counted;
  which Python checker the typing requirements are stated against). Some
  now have a clear front-runner, none has been ruled on by the user.
- Findings: empirical results with a command that reproduces them.
- The plan's ten hypotheses, each now held, refuted or split.
- Defects in the spec's text (F4 against F8; a sketch that leaks a
  connection) and proposed rewordings, some factual, some dependent on a
  ruling.
- Prior art: what each surveyed library chose.
- The user's own inputs (so far: a parallel Python implementation).
- Sentences of the spec that are true only of JavaScript.

Constraints already decided:

- Standing is marked where text enters. The user's rulings and the agents'
  recommendations must never be confusable; an unruled decision shows its
  recommendation as agent-authored and vetoable. See the user's global
  instructions on `[!DRAFT]` and `[!@bukzor]`.
- One home per fact. The spike READMEs and code stay where they are as the
  witnesses; a collection item links to its evidence and states the finding
  in a sentence, and does not copy a README.
- Do not edit `SPEC.md`. If the right design would fold the spec's
  requirements into a collection, propose that in the manifest; do not do it.
- Fewer collections is better. A collection must earn its `CLAUDE.md`.

Deliver:

1. The skeleton under `docs/dev/`: each collection's directory, `CLAUDE.md`,
   schema if its items carry frontmatter, and a roll-up only where there is
   something to say at collection scope. `llm.kb-validate docs/dev/` and the
   link validator clean.
2. Two or three fully written exemplar items per collection, chosen to stress
   the shape: for decisions, include the reply-routing decision (it has four
   candidates and the most evidence) and one small one.
3. `docs/dev/results-kb-manifest.md`: every item worth persisting, one line
   each, with its target path and the README sections it draws on, grouped
   so that a later wave can hand each group to one agent with a disjoint file
   list. Also list what you judged not worth persisting, and why. This file
   is scaffolding and will be deleted once the collections are populated.

**Scope (only these files):** new collections and their schemas and roll-ups
under `docs/dev/` (not `SPEC.md`, not `design-space-exploration.*`),
`docs/dev/results-kb-manifest.md`, this file.

## Steps

- [x] Read SPEC, plan, 11 READMEs, handoff open questions; load llm-kb and the three ledger skills
- [x] Enumerate and categorize every item (in the manifest)
- [x] Skeleton: `docs/dev/claims.{md,jsonschema.yaml}`, `claims.kb/` with three theories
- [x] Exemplars: decisions (reply routing, Python checker), findings, spec amendments, user input
- [x] Manifest with groups and disjoint file lists
- [x] Validators and ledger scans clean; commit

## Decisions

- Adopted `Skill(llm-claims-kb)`: one ledger, `docs/dev/claims.kb/`. Its
  `standing:` is the constraint on voice made machine-readable (`open`
  decision, `agent` front-runner, `user` ruling, `verdict:` for losers),
  and `verify:` is exactly a finding's reproduce command, so findings are
  certified (`bare`) and need no judge. Its scans (grounding, flatten)
  serve wave 5 as they stand.
- Adopted from `Skill(llm-design-kb)` only the decision-point practice
  (candidates as files, losers kept struck), and its default home. Declined
  its six-rung tower: the spikes' results are evidence about a design that
  lives in `SPEC.md`, not a why/how chain; folding the spec in is proposed
  in the manifest for after wave 5.
- Declined `Skill(llm-discourse-graph)`: its five node types would need a
  `sources.kb/` duplicating the READMEs and a `questions.kb/` beside
  decisions, and its own skill sends normative content (decisions) to a
  design record.
- Three collections, not more. Spec defects and JavaScript-only sentences
  are one type, an edit to the spec, so one `spec-amendments.kb/`. Prior
  art enters as findings verified by pinned sources, not its own
  collection. The user's input is a claim at the ledger root. Hypotheses
  stay in the plan; their verdicts are a table in the manifest.
- An edit that holds only if one candidate wins lives in that candidate,
  not in amendments, so each spec change has one home.
- Deviation: reply routing has three candidates, not four. Declared
  routing reduces to `wrap` on the wire (DR), so it is its own decision
  (`child-routing-declaration`), which composes with any routing answer.
  The message envelope is a row of reply routing, not a decision.
- Wrote eleven findings, not two or three: the two exemplar decisions and
  three amendments needed their `why:` targets to exist for the link
  validator.
- The user rules by editing only the decision file's Ruling section; a
  later agent propagates standings and verdicts.

## Open Questions

- Is `standing: agent` right for amendments? Under llm-claims it means
  "in force, silence is consent", but only the user edits `SPEC.md`.
- `llm-claims-kb-ownership` reports 0 stipulations for the root
  `docs/dev/claims.md`, so the shared vocabulary there is unpoliced.

## Final report

- Checks: `llm.kb-validate docs/dev/` 39 files, 0 errors; link validator
  0 broken; `llm-claims-kb-mentions` 0 unresolved; ownership 0 trespasses;
  graph acyclic; all 11 findings' `verify:` commands exit 0.
- Ledger: `docs/dev/claims.md` (shape, vocabulary, scans),
  `docs/dev/claims.kb/` (CLAUDE.md, three theories, exemplars).
- Manifest: `docs/dev/results-kb-manifest.md`: groups G1 to G5 with
  disjoint files, the hypothesis verdict table for the plan, the spec-fold
  proposal, and what is not persisted.
