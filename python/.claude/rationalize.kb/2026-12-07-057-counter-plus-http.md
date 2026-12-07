---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the owner's two sentences, 2026-12-07; the criteria
  - docs/dev/claims.kb/generalized-mvc.md # only the claims ACCEPTANCE and TEA_ALT_PROOF, and what they cite; read only
  - python/.claude/todo.kb/2026-12-07-000-Composition-is-an-operation.md
  - python/README.md
  - python/ask.py
  - python/canvas.py
  - python/traces.py
  - python/tea/ # as needed
  - spec/README.md
  - trash/054/ # counter.py, pair.py: a reviewer's probe of a counter that fetches; a start, not a pattern
  - measure/README.md # read only
---

# Counter plus HTTP, by `Par`

**Parent:** [the plan](../rationalize.md) (fifty-seventh)

## Problem Statement

The composition operation's acceptance test, asked by the coordinator
(`generalized-mvc-boss`, 2026-12-07; the root `CLAUDE.md` gives this plan
the unit): Elm's counter and Elm's HTTP example, each written as a program
of ours, put side by side by `tea.Par`, the size compared against Elm's,
and a trace that replays. The ledger's ACCEPTANCE and TEA_ALT_PROOF say
what it must show; read them and hold the work to their words.

- **The two programs**, each in its own file beside `ask.py`, each
  following the Elm guide's example of the same name as closely as our
  design allows (the counter of "Buttons"; the HTTP example that fetches a
  text and shows loading, failure or the text). Keep Elm's sources, as the
  guide gives them, under `trash/057/elm/` for the comparison; fetch them
  from the guide if you can, and say so if you wrote them from memory.
- **Side by side**, by `tea.Par`, with nothing hand-written between them
  unless something forces it; if something does, that is a finding.
- **A host** for it: the HTTP cause performed by a module of its own. For
  the tests and the trace, a module that answers from a table (success and
  failure both). A real one over `urllib` is wanted only if it is a few
  lines and nothing in the tests touches the network.
- **A trace** of the pair under `spec/`, written by `traces.py` as the
  others are, that reads back and replays with no divergence; the existing
  traces unchanged.
- **The size compared**: lines and the scorer's reading of each program
  beside Elm's lines for the same, in a small table, with what accounts
  for each difference. Honest either way.
- Tests in the style of `ask_test.py`.

**A gap is a finding, not something to route around.** If `tea/` makes any
of this awkward, wrong or impossible, do not change `tea/` and do not bend
the program to hide it: write the program the plain way, record what
happened in Open Questions (what you wrote, what it did, what you would
have expected), and go on with the least workaround, marked. `python/tea/`
and the spec's laws are outside your scope: two other agents are
formalizing them as they stand.

The README gains the two programs in its list. The record last. Do not
push. In the Final report: the comparison table; each finding about
`tea/`, most serious first; and whether ACCEPTANCE and TEA_ALT_PROOF are
shown, each in a sentence, by their own words.

**Scope (only these files):** `python/*.py` new files for the two
programs, their pair and tests; `python/traces.py`, `python/traces_test.py`;
`python/README.md`; `spec/**` for the new trace and one line of the
README's list of traces; `trash/057/**` (untracked). Not `python/tea/**`.

## Steps

## Decisions

## Open Questions

## Final report
