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

- [x] Read both integration READMEs, every decision and candidate they bear on, and the findings those cite.
- [x] New findings (11), each with a `verify:` run and seen exit 0 from the repository root.
- [x] Edits to seven existing findings, `core-line-counts` first.
- [x] Edits to 15 decisions and their candidates.
- [x] `claims.md` non-claim tokens; `llm.kb-validate`, `llm-claims-kb-mentions`, a link and anchor check.

## Decisions

- **Marked a front-runner for LINE_BUDGET: the non-blank rule, one number, docstrings as comments.** The
  README says only a per-language budget survives. The count says otherwise: the two complete cores are 213
  (TypeScript) and 215 (Python, 24 docstring lines excluded), so a split buys nothing; it buys 18 percent only
  under the formatted-line rule. The number stays the user's. Vetoable; if the user counts docstrings, Python
  is 239 and the case for two numbers returns.
- **Not a new decision: whether the core's `batch` normalizes.** One honest alternative (the module keeps its
  5-line step), no independent stakes. It is a stated question and cost inside CHILD_ROUTING_DECLARATION.
- **Not a new decision: how a TypeScript application learns of a swallowed fail-stop error.** It has two
  candidates (`onFailure`, a `queueMicrotask` rethrow) but exists only if fail-stop is chosen, so it is an
  open point inside the fail-stop candidate, with the spike's pick named and nothing built. DISPATCH_SYNCHRONY's
  condition now names it.
- **The unrouted-message annotation is not an amendment.** It holds only if pyright is the named checker, so
  it is in the pyright candidate's spec changes, per the amendment collection's rule.
- **STALE_CHILD_REPLIES has no front-runner.** The hazard is measured for no-instance; the instance field is
  still unbuilt.
- **Not filed: "a dispatch from `render` was stranded in the earlier loop".** The integrated spike has no test
  for it, so no verify command. The behaviour is pinned for the runtime loop by RECONCILE_PER_DRAIN.
- **Two README figures differ from what I measured.** The TypeScript wrong-payload error is 7 lines, not 8;
  Python's docstring lines are 24 by `ast`, not 25. The ledger carries my figures.
- **Fixed three defects outside the results:** a dead README anchor in `route-in-identity`, missing link
  definitions in `resource-home.kb/subscription-owns.md`, and the unlisted token `B023`.

## Open Questions

- Whether the non-blank, docstrings-as-comments rule is what the user wants; it carries LINE_BUDGET.
- `onFailure` versus a `queueMicrotask` rethrow in TypeScript, and whether Python needs `on_error`.
- Whether the core's `batch` normalizes.
- Within-one-drain re-add of a keyed row keeping its old source: argued in two candidates, tested nowhere.

## Final report

Checks: `llm.kb-validate docs/dev/claims.kb` 165 files, 0 errors; `llm-claims-kb-mentions` 0 unresolved;
`llm-claims-kb-ownership --trespass` 0; the graph is acyclic; no broken `why:` path, link definition or
README anchor. All 19 new or edited findings' `verify:` commands exit 0 from the repository root.

New findings, in `docs/dev/claims.kb/findings.kb/`: `front-runners-in-one-core`,
`declared-children-over-constructor-tags`, `fail-stop-surfacing`, `void-handler-return-as-cancel`,
`draw-device-link-is-a-name`, `python-message-type-inference`, `python-constructor-positional-call`,
`python-forged-batch-node`, `keyed-child-reused-id-late-reply`, `integrated-typescript-error-texts`,
`typescript-inline-handler-inference`. Edited: `core-line-counts`, `forged-node-literals`,
`python-forged-handler-set`, `fail-stop-cost`, `declared-children-port`, `pyright-strict-typing`,
`constructor-tag-message-envelope`.

Decisions edited (decision and candidates): line-budget, node-brand, child-routing-declaration,
failure-policy, dispatch-synchrony, command-cancellation, stale-child-replies, subscription-identity,
reply-routing, reply-type-carrier, resource-home, draw-placement, python-checker, python-handle,
core-node-namespace. Spec amendment edited: `t2-t3-type-check-wording`. Rulings sections stay empty.

Deviations: none from the scope. Verify commands write scratch under the spikes' gitignored `trash/`.
