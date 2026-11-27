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

- [x] Read required reading, the manifest's G5 lines and the cited READMEs
- [x] Recount the line figures; write `findings.kb/core-line-counts.md`, verify exits 0
- [x] Write `decisions.kb/line-budget.md`, its three candidates and schema
- [x] Write the ten amendments
- [x] `llm.kb-validate docs/dev/claims.kb`: 0 errors; `llm-claims-kb-mentions` clean on my files
- [x] Commit

## Decisions

- CORE_LINE_COUNTS gives two columns, not the manifest's four numbers. The
  READMEs mix scales: 153 (runtime loop) and 227 (Python) are every
  formatted line; 224 (Elm-style) and 188 (constructor tag) are formatted
  non-blank, non-comment lines (full Prettier output is 259 and 242). The
  manifest line read them as one scale.
- "The Python formatter costs about 45 lines" is the 44 blank lines in the
  file, not a measured formatter cost; the finding says so.
- ACCEPTANCE_FUNCTION_WORDING does not use the manifest's "no closure or
  lambda": that admits named module-level functions and so pre-judges
  REPLY_ROUTING. It adds "a class used as a data type is not a function here".
- A1_HANDLER_KEY: SPEC's A.1 has no sentence "keyed by `type`"; the spike's
  table row was a summary. The amendment adds the missing sentence instead.
- F7_ENVIRONMENT leaves "runs unchanged in a worker or in Node" untouched
  (WORKER_SPLIT_GUARANTEE's); F9_CONTEXT_MANAGER says nothing of start timing
  or re-raise (PYTHON_HANDLE_START, FAILURE_POLICY).
- PACKAGING_NEUTRAL does not endorse "extras" as the peer-dependency
  counterpart; the spike named them, tested nothing.
- LINE_BUDGET has no front-runner: the cores measured are not like for like.

## Open Questions

- F2's data-in-Python definition (hashable, no NaN) is not in my files; it
  belongs to the data-value decision.
- F8_THREAD_CONFINEMENT cites `findings.kb/python-thread-affinity.md`, which
  G2 is writing; it dangles until then.
- F8's "error on a foreign thread" versus automatic marshalling was not tested
  against each other.

## Final report

Written: `claims.kb/findings.kb/core-line-counts.md`;
`claims.kb/decisions.kb/line-budget.md`, `line-budget.kb/{formatted-lines,non-blank-lines,per-language-budget}.md`,
`line-budget.jsonschema.yaml`; amendments `f2-closed-union`,
`f7-language-neutral-environment`, `f8-thread-confinement`,
`f9-handle-context-manager`, `t2-t3-type-check-wording`,
`acceptance-function-wording`, `acceptance-python-programs`,
`p1-p2-packaging-language-neutral`, `p4-p6-ecosystem-names`,
`a1-handler-table-key` in `claims.kb/spec-amendments.kb/`.
Checks: the finding's verify exits 0; `llm.kb-validate` 78 files, 0 errors.
Deviations: the four above, under Decisions. Evidence against the manifest:
the line figures are on mixed scales, and A.1 has no "keyed by type" text.
