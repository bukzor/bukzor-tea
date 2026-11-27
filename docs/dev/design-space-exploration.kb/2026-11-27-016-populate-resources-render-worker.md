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

# `populate-resources-render-worker`: write manifest group G4 into the claim ledger

**Parent:** <https:../design-space-exploration.md> (wave 4)

## Problem Statement

Eleven spikes reported in `spikes/<slug>/README.md`, organized by who
looked. A design unit has since laid out one claim ledger,
`docs/dev/claims.kb/`, organized by what was learned: findings (certified
by a command), decisions (each a question with its candidate answers as
files), and amendments to the spec. It wrote a few exemplars of each and a
manifest listing every remaining item with its target path and sources.
Four sibling units are writing the other groups now; yours is the group
headed "G4. Resources, rendering and the worker split" in the manifest.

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

**Scope (only these files):** the paths listed under "G4. Resources, rendering and the worker split" in
`docs/dev/results-kb-manifest.md` (with each decision's candidate directory
and one-line schema), any exemplar that group is told to amend, this file.
Not the manifest itself, not `SPEC.md`, not any spike.

## Steps

- [x] Read required reading and the GR, WS and PA READMEs and code
- [x] Seven findings, each `verify:` run from the repo root, exit 0
- [x] Three decisions with candidates and schemas
- [x] Three amendments
- [x] `llm.kb-validate` clean (0 errors); `llm-claims-kb-mentions` clean

## Decisions

- WORKER_VIEW_LATENCY: the README's "p95 3-4 ms" is machine-dependent (a
  re-run gave 1.1 ms). The verify asserts only worker p95 > in-process p95;
  the "one frame" is stated as by construction, not measured.
- SPLIT_ADAPTER_TEARDOWN: the README found the leak through a hung bench,
  with no test. The verify is an inline script on the adapter alone with a
  fake port; it certifies `close()` stops sources, not the hang itself.
- PRIOR_ART_RESOURCES: certified by two greps on default branches (can go
  stale). Hyperapp's "closures" is read from `patchSubs` (stop function in
  slot 2). The effect-manager whitelist is uncertified and said so.
- RESOURCE_HOME: front-runner subscription-owns as the manifest marks;
  ids-in-model and render-holds were never coded, so they cite only the
  leak and the draw count and say they are argued.
- WORKER_SPLIT_GUARANTEE: no front-runner, as the manifest says; the spike
  shows the split works under both designs, so it favours neither wording.
- F8_HANDLERS_IN_DRAIN rests on DRAW_IN_RENDER_COUNT only by the spike's
  design (handlers ran in the drain); no spike tested a core that delays
  them. Said in the file. It leaves F8's last sentence to DRAW_PLACEMENT.
- TERMS_ADAPTERS_PER_RUN cites SUBSCRIPTION_OWNED_RESOURCE (the per-run
  owner object); the spike has no finding of its own for it.

## Open Questions

- Whether a verify that depends on live GitHub default branches
  (PRIOR_ART_RESOURCES) is acceptable, or should be pinned to a commit.
- `claims.md` `non-claim-tokens:` needed no additions.

## Final report

Checks: all seven `verify:` commands exit 0 from the repo root;
`llm.kb-validate docs/dev/claims.kb` 0 errors; mentions scan 0 unresolved.
Deviations from the brief: none beyond Decisions above; no exemplar
amended (the manifest gave G4 no `why:` edits). Where things live: seven
findings in `claims.kb/findings.kb/` (factory-resource-leak,
subscription-owned-resource, draw-in-render-count, worker-view-latency,
split-adapter-teardown, split-adapter-public-api,
prior-art-resource-homes); decisions `resource-home`, `draw-placement`,
`worker-split-guarantee` (+ `.kb/` candidates and schemas) in
`claims.kb/decisions.kb/`; amendments f8-handlers-run-in-drain,
terms-adapters-per-run, addendum-split-adapter-teardown in
`claims.kb/spec-amendments.kb/`. Links to G1/G2 items resolve once they land.
