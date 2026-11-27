---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - ./CLAUDE.md
  - ../claims.md
  - ../claims.kb/CLAUDE.md
  - ../claims.kb/findings.kb/CLAUDE.md
  - ../claims.kb/decisions.kb/CLAUDE.md
  - ../claims.kb/spec-amendments.kb/CLAUDE.md
  - ../results-kb-manifest.md
---

# `populate-routing-and-types`: write manifest group G1 into the claim ledger

**Parent:** <https:../design-space-exploration.md> (wave 4)

## Problem Statement

Eleven spikes reported in `spikes/<slug>/README.md`, organized by who
looked. A design unit has since laid out one claim ledger,
`docs/dev/claims.kb/`, organized by what was learned: findings (certified
by a command), decisions (each a question with its candidate answers as
files), and amendments to the spec. It wrote a few exemplars of each and a
manifest listing every remaining item with its target path and sources.
Four sibling units are writing the other groups now; yours is the group
headed "G1. Routing and its types" in the manifest.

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

**Scope (only these files):** the paths listed under "G1. Routing and its types" in
`docs/dev/results-kb-manifest.md` (with each decision's candidate directory
and one-line schema), any exemplar that group is told to amend, this file.
Not the manifest itself, not `SPEC.md`, not any spike.

## Steps

- [x] Read required-reading, `Skill(llm-claims-kb)`, and the spike READMEs and code behind each line
- [x] 18 findings written; each `verify:` run from the repo root, exit 0
- [x] 5 decisions, 13 candidates, 5 one-line schemas
- [x] Amendment `t3-program-helper`; `why:` edit to `reply-routing.kb/string-tag.md`
- [x] `llm.kb-validate docs/dev/claims.kb`: 0 errors; `llm-claims-kb-mentions`: none on my files

## Decisions

- No front-runner on NODE_BRAND, CORE_NODE_NAMESPACE, STALE_CHILD_REPLIES,
  as the manifest says; each states the evidence that would produce one.
  Front-runners: REPLY_TYPE_CARRIER leaf-phantom, CHILD_ROUTING_DECLARATION
  declared-children-adapter, both as the manifest marks.
- Elm-style and constructor-tag spikes state the reply pair in the adapter's
  constructor (`Cmd.of<Q, R>`), not on the leaf. Recorded as a third spelling
  inside REPLY_TYPE_CARRIER_LEAF_PHANTOM and the finding, not a third candidate.
- Avoided label-shaped tokens (`E6`, `R1`, `NONE`...) in my files rather than
  edit `claims.md`'s `non-claim-tokens:` (out of scope).
- Verify commands that probe a spike write only into its gitignored `trash/`.

## Open Questions

- Manifest says the registry collides "silently". I ran a probe: two adapters
  declaring different reply types for one `type` is a loud TS2717 error; equal
  types merge silently. Recorded in REPLY_TYPE_CARRIER_REGISTRY as checked
  ad hoc, not a finding. Also the spike's registry has no leaf set, so T2 was
  never exercised through it.
- FORGED_NODE_LITERALS: `{}` passes only in first-order; Elm-style needs a
  forged leaf, constructor-tag a forged map node. Manifest said `{}` for all.
- STANDALONE_UPDATE_INFERENCE: only first-order has the failing case in code;
  Elm-style's array-for-pair error is README-only (helper success is tested).
- ROUTING_NONE_COLLAPSES: Elm-style has no such rule and no test; not claimed.
- EFFECT_TEA_SIZE: the 51% is a hand classification whose name list was not
  kept; `verify:` certifies only the 777-line report and 1738-line `compose.ts`.
- EFFECT_TEA_ROUTING: same shape as `wrap`, but different field names plus an
  instance number; the finding says so.
- Declared-children port was built over `wrap` only; stated as a cost.
- `python-types` README quotes P7 as "invariant"; pyright 1.1.414 on the
  stripped file says "covariant". Not mine to fix (exemplar `routing-error-texts`
  territory); flag to the coordinator.

## Final report

Checks: all 18 `verify:` commands exit 0 from the repo root (`git status`
clean outside `docs/dev/claims.kb/` apart from sibling units); `llm.kb-validate
docs/dev/claims.kb` 149 files, 0 errors. Dangling links: none in my files.

Where: findings in `docs/dev/claims.kb/findings.kb/` (18, manifest names);
decisions `reply-type-carrier`, `node-brand`, `core-node-namespace`,
`child-routing-declaration`, `stale-child-replies` in `decisions.kb/` with
`.kb/` candidates and schemas; `spec-amendments.kb/t3-program-helper.md`;
`string-tag.md` `why:` gained the two findings. Rulings left empty.
