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

# `populate-loop-failure-effect`: write manifest group G2 into the claim ledger

**Parent:** <https:../design-space-exploration.md> (wave 4)

## Problem Statement

Eleven spikes reported in `spikes/<slug>/README.md`, organized by who
looked. A design unit has since laid out one claim ledger,
`docs/dev/claims.kb/`, organized by what was learned: findings (certified
by a command), decisions (each a question with its candidate answers as
files), and amendments to the spec. It wrote a few exemplars of each and a
manifest listing every remaining item with its target path and sources.
Four sibling units are writing the other groups now; yours is the group
headed "G2. The loop, failure and the Effect flavor" in the manifest.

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

**Scope (only these files):** the paths listed under "G2. The loop, failure and the Effect flavor" in
`docs/dev/results-kb-manifest.md` (with each decision's candidate directory
and one-line schema), any exemplar that group is told to amend, this file.
Not the manifest itself, not `SPEC.md`, not any spike.

## Steps

- [x] Verify commands tried, then run from the repo root (scratch in `spikes/*/trash/`, `trash/prior-art/`)
- [x] 19 findings in `findings.kb/` (the manifest lists 19; its "20" was a miscount)
- [x] 5 decisions, 11 candidates, 5 one-line schemas in `decisions.kb/`
- [x] 5 amendments in `spec-amendments.kb/`
- [x] `why:` edits to exemplars: none (the manifest tells G2 to make none)
- [x] `llm.kb-validate` 0 errors; `llm-claims-kb-mentions` 0 unresolved; link check clean on my files

## Decisions

- Prior-art findings pin each source by commit and fetch it with `curl`, since
  PA's `trash/` copies are gitignored. All pins are the default-branch heads of
  2026-11-27, the day PA read them.
- A mutation-based `verify:` copies a loop into a scratch `trash/` dir and runs
  the guard-removed version expecting failure (`! cmd`); the unmutated run is the
  control. The TypeScript mutant's test is named `check.ts`, since `node --test`
  discovers `*.test.ts` under `trash/` and would fail the control on a rerun.
- Fail-stop's `catch` covers observe and render by construction, but only update,
  a handler and a failing source start are tested. The finding says so.
- Effect 3 cancellation timing and defect silence are the spike's hand checks in
  a gitignored copy. Each finding certifies Effect 4.1.6 and says the 3 half is
  not reproducible. The A3 compile result on 3.22.5 is reproduced afresh in a
  scratch install.

## Open Questions

- Where the manifest and the spike disagree (recorded in the items):
  - PRIOR_ART_FAILURE: redux-loop rethrows only a synchronous throw; a rejected
    promise with no `failActionCreator` is logged and lost (cmd.js, pinned).
  - A1_CANCEL_TYPE: the TypeScript half (`unknown`) has no evidence;
    `() => void` already accepts a value-returning function (tsc check). The
    amendment is Python's and offers `unknown` only as optional.
  - PRIOR_ART_SYNC_READS: the Hyperapp/Raj "read directly" cells rest on
    absence and are left out; `Random.step` is now verified.
  - Q2_TEST_INTERPRETER: it does not clearly "hold under every answer". Under
    the data designs equality already covers routing, so the helper is a
    convenience there. The amendment says so; the user may prefer a decision.
- FAILURE_POLICY and DISPATCH_SYNCHRONY interact in a way the manifest omits: a
  TypeScript fail-stop must rethrow outside the adapter's stack, either with a
  `queueMicrotask` (keeping it in F7 for error reporting) or a recorded error on
  the handle. Both candidate files flag it; neither was built in TypeScript.

## Final report

Checks: all 19 `verify:` commands exit 0 from the repo root (re-run after the
last edit); `llm.kb-validate` over my files: 0 errors; mentions: 0.
Deviations: 19 findings, not 20; prior-art cells and Effect 3 halves narrowed
as above. No exemplar edited, no spike or SPEC.md touched.

Where things live, under `docs/dev/claims.kb/`: 19 files in `findings.kb/`
(the manifest's G2 names); decisions `failure-policy` (*fail-stop),
`dispatch-synchrony` (*sync-drain), `command-cancellation` (*cancel-functions),
`sync-reads` (*read-command), `python-handle` (no front-runner), each with its
`.kb/` and `.jsonschema.yaml`; amendments a1-cancel-return-type,
a3-effect-version, a3-teardown-timing, p5-flavor-package-rules,
q2-test-interpreter.
