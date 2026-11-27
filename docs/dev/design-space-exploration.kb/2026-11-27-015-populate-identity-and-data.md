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

# `populate-identity-and-data`: write manifest group G3 into the claim ledger

**Parent:** <https:../design-space-exploration.md> (wave 4)

## Problem Statement

Eleven spikes reported in `spikes/<slug>/README.md`, organized by who
looked. A design unit has since laid out one claim ledger,
`docs/dev/claims.kb/`, organized by what was learned: findings (certified
by a command), decisions (each a question with its candidate answers as
files), and amendments to the spec. It wrote a few exemplars of each and a
manifest listing every remaining item with its target path and sources.
Four sibling units are writing the other groups now; yours is the group
headed "G3. Subscription identity and what counts as data" in the manifest.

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

**Scope (only these files):** the paths listed under "G3. Subscription identity and what counts as data" in
`docs/dev/results-kb-manifest.md` (with each decision's candidate directory
and one-line schema), any exemplar that group is told to amend, this file.
Not the manifest itself, not `SPEC.md`, not any spike.

## Steps

- [x] Read required reading, manifest G3, the nine cited README sections
- [x] Nine findings, each `verify:` run from the repo root, exit 0
- [x] SUBSCRIPTION_IDENTITY with three candidates, schema
- [x] DATA_VALUE_DOMAIN with two candidates, schema
- [x] `llm.kb-validate docs/dev/claims.kb`: 64 files, 0 errors

## Decisions

- Manifest says "refutes the spec's keys are mandatory" for ES; the
  runtime-loop README did build keys. Recorded as a disagreement in
  ELM_LOOP_KEYED: the later spike (ES) is right, the mapper refresh holds.
- Kept the front-runners the manifest marks (request-and-route,
  json-safe-values). For json-safe I stated the cost the manifest omits:
  spec A.2's `IDBValidKey` (Date, ArrayBuffer) is barred; the draft asks the
  user to rule on a split (cloneable payloads, JSON-safe requests).
- Request-shared is not Elm-only: noted that under first-order the core could
  diff the request apart from the route (argued in declared-routing, unbuilt).
- Prior-art and effect-tea findings verify by `gh api` at pinned commits
  (Hyperapp 5a113fa, elm/time dc3b75b, effect-tea df46d6a); the PA README's
  URLs were unpinned (master/main), so I pinned them.
- No exemplar edit: the manifest gives G3 no `why:` additions.

## Open Questions

- Whether sharing one source across routes was ever wrong in practice: no
  spike measured it (said in SUBSCRIPTION_IDENTITY).
- The request/payload domain split is untested.

## Final report

Wrote 9 findings in `docs/dev/claims.kb/findings.kb/`, plus decisions
`subscription-identity` (keyed, request-shared, *request-and-route) and
`data-value-domain` (*json-safe-values, cloneable-values) with
`.kb/` dirs and schemas under `decisions.kb/`. All nine `verify:` commands
ran exit 0; validator clean. Links to `reply-routing.md` resolve; none dangle.
Deviations: see Decisions. Evidence against the brief: the manifest's
"keys mandatory" premise for Elm-style is false (ES), and json-safe conflicts
with A.2's `IDBValidKey`.
