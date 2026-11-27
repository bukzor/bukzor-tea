---
managed-by: Skill(llm-subtask)
status: open
required-reading:
  - ./CLAUDE.md
  - ../claims.md
  - ../claims.kb/CLAUDE.md
  - ../claims.kb/findings.kb/CLAUDE.md
  - ../claims.kb/decisions.kb/CLAUDE.md
  - ../claims.kb/spec-amendments.kb/CLAUDE.md
  - ../../../spikes/integrated-typescript/README.md
  - ../../../spikes/integrated-python/README.md
---

# `fold-integration-results`: bring the ledger up to date with the two integration spikes

**Parent:** <https:../design-space-exploration.md> (wave 6)

## Problem Statement

The claim ledger, `docs/dev/claims.kb/`, was written from eleven spikes that
each tested one idea alone. Two integration spikes have since built a single
core per language that takes every recommended answer at once. They confirm
that the recommendations compose, and they contradict or sharpen the ledger in
several places. The user is about to rule on the decisions by reading the
ledger, so a ledger that still says what the integration spikes disproved
would mislead the rulings. You are the only writer in the ledger for this
unit.

Load `Skill(llm-claims-kb)`. Read both integration READMEs in full, then
every decision file and candidate they bear on. For each result in the two
READMEs, do one of three things, and record which in your Decisions section
only where it was a judgment call:

- A new result becomes a finding, in the collection's form, with a `verify:`
  command you have run and seen exit 0 from the repository root.
- A result that contradicts or narrows an existing item is an edit to that
  item, stating what is true now. The ledger describes the present state; it
  carries no account of what it used to say.
- A result that changes how a decision's candidates compare is an edit to the
  decision and its candidates: the comparison table, what each keeps and
  costs, the `why:` links, and the recommendation if the evidence moves it.
  A recommendation stays agent-authored and vetoable, and the Ruling section
  stays empty. Where a decision had no front-runner and now has evidence for
  one, say what the evidence is and mark one only if it is clear.

What the coordinator already sees, as a starting list and not a limit:

- Both languages: the complete core exceeds 200 lines under both counting
  rules; hand-written and declared parents compare equal only because the
  combinator normalizes its batches, which the core does not; the link from a
  draw command to its device is only a name; declared children now exist
  over constructor tags, in both languages.
- TypeScript: a recorded fail-stop error reaches no one when an adapter
  swallowed the throw, because TypeScript has no point like the exit of a
  `with` block; a handler typed `Cancel | void` can return a non-function
  that the loop then calls; inline handlers needed `NoInfer`; a dispatch from
  `render` was stranded in the earlier loop.
- Python: the message type is inferred from where messages are produced, so
  an unrouted message drops out and needs an annotation, which narrows the
  claim that T3 holds; the rule that a routed payload lives in `value` does
  not apply; a hand-built batch node passes as any command, so the forged-node
  hole is not TypeScript-only.

New open questions the spikes raise (whether the core's `batch` should
normalize; how a TypeScript application learns of a swallowed fail-stop
error) are decisions if they have two honest candidates, and otherwise a
stated cost inside the decision they belong to. Fewer new decisions is
better.

Finish with `llm.kb-validate docs/dev/claims.kb` clean and no broken link
inside `docs/dev/claims.kb`.

**Scope (only these files):** `docs/dev/claims.kb/` and its schemas and
roll-ups, this file. Not `SPEC.md`, not the plan, not any spike.

## Steps

## Decisions

## Open Questions

## Final report
