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
  - ../results-kb-manifest.md
---

# `populate-size-and-js-only`: write manifest group G5 into the claim ledger

**Parent:** <https:../design-space-exploration.md> (wave 4)

## Problem Statement

Eleven spikes reported in `spikes/<slug>/README.md`, organized by who
looked. A design unit has since laid out one claim ledger,
`docs/dev/claims.kb/`, organized by what was learned: findings (certified
by a command), decisions (each a question with its candidate answers as
files), and amendments to the spec. It wrote a few exemplars of each and a
manifest listing every remaining item with its target path and sources.
Four sibling units are writing the other groups now; yours is the group
headed "G5. Size, and the sentences true only of JavaScript" in the manifest.

The readers are the user, who will rule on decisions by editing them in
place and who has no memory of the spikes' vocabulary, and later agents
implementing the library in TypeScript and Python. Write every item so it
stands alone in plain language. The exemplars already in each collection
show the shape and the voice; match them.

Load `Skill(llm-claims-kb)` before writing. For each line of your group:

- Go to the cited README sections and the code behind them. The manifest
  line is a summary written from the READMEs, not a source: if the spike
  does not support it, write what the spike does support and record the
  difference under Decisions. Several READMEs disagree with each other;
  where two bear on one item, say so in the item.
- A finding states the result in a sentence and carries a `verify:` command
  that you have run and seen exit 0 from the repository root. It links its
  spike; it does not copy the README.
- A decision is a question the user could answer. Its candidates are honest:
  each says what it keeps, what it costs, and what it would change in
  `SPEC.md`. Where the manifest marks a front-runner, mark it as the
  exemplars do, agent-authored and vetoable; where the evidence does not
  support a front-runner, leave none. Never write in the user's voice, and
  leave the Ruling section empty.
- Where the manifest tells your group to add a `why:` entry to an exemplar,
  that one edit is in your scope.

A link to an item another group is writing may dangle until they land; the
coordinator runs the link validator at the end. `llm.kb-validate` must be
clean on your own files.

**Scope (only these files):** the paths listed under "G5. Size, and the sentences true only of JavaScript" in
`docs/dev/results-kb-manifest.md` (with each decision's candidate directory
and one-line schema), any exemplar that group is told to amend, this file.
Not the manifest itself, not `SPEC.md`, not any spike.

## Steps

## Decisions

## Open Questions

## Final report
