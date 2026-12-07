---
managed-by: Skill(llm-subtask)
status: done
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

Read at `20edd4f`.

- [x] Elm's sources fetched, not from memory: `evancz/guide.elm-lang.org`,
      `book/architecture/buttons.md` and `book/effects/http.md`, in
      `trash/057/elm/` (`Buttons.elm`, `Book.elm` extracted)
- [x] `counter.py`, `book.py`, `web.py` and their tests, each test seen red
- [x] The trace, `spec/counter-and-book/traces/clicked-up-up-down.jsonl`
- [x] The size compared (`trash/057/count.py`, `trash/057/score.out`)
- [x] README lines; the record

## Decisions

- The HTTP cause is its own module, `web.py` (`Get`; `Got` or `GetFailed`;
  `fetching` over urllib, `answering(table)`), as `Http` is Elm's, so any
  program may cause it. Two result classes: each event is its own class.
- No pair file: the pair is `tea.Par(counter.Counter(), book.Book())`.
- The counter's view names what its buttons' clicks give
  (`Button("-", Decrement())`): DATA_PORTS's cost, counted. The book's view
  is the text shown; Elm's `pre` names no input, so it is dropped.
- typeshed types `urlopen` as `Any`: called through a typed name, as
  `wire.py` does `vars`. `fetching` is tested over `file:` URLs only.

## Open Questions

Findings about `tea/`, most serious first. Nothing is hand-written between
the parts, and no workaround was needed in the pair.

1. A click a part's view names does not compose. `Par` places messages,
   causes and subscriptions, not the inputs a view names: in
   `Par(Counter(), Counter())` the first's "+" names `Increment()`, and given
   as named it increments both (`trash/057/probe.py`, `probe.out`). A host
   could place it by the view's tuple position, which nothing states. The
   pair escapes only because one part holds `Increment`. In Elm, `Html.map`.
2. Two parts' traces cannot be read if their classes share a bare name:
   `vocabulary(ask, canvas)` raises (both `View`). Parts written apart will
   collide (`View`, `Model`, `Msg`); these two were named around it.
3. `init` causes nothing, so the book gets at `Started`, a subscription held
   for life. No line is lost: it replaces Elm's nested `Result` case.

## Final report

Checks pass (90 tests); the other traces are unchanged. Lines are code only:
no blank, comment or docstring.

| Program | Elm | Ours | Scorer | What differs |
| ------- | --: | ---: | -----: | ------------ |
| counter | 24 | 31 | 18 | +4 `Button`, +4 `Msg` as classes, +3 subscriptions, +2 class, +1 import; -4 view, -2 `main`, -1 `init` |
| book | 45 | 43 | 25 | +6 state as classes, +2 imports, +2 class; -7 `main`, -4 `init` (its get moves to `Started`), -1 `Msg` |
| `web.py` | elm/http | 34 | 13 | the library Elm ships, and two host modules |
| the pair | a parent, unwritten | 1 | -- | `tea.Par`; Elm's needs `Cmd.map`, `Html.map` |

- TEA_ALT_PROOF, "matching Elm's version in size and in replay fidelity":
  shown, each program within seven lines of Elm's with DATA_PORTS counted,
  and the trace replays with no divergence; finding 1 bounds the views.
- ACCEPTANCE, "counter-plus-HTTP is owed": paid in Python; not in the
  "readable TypeScript" it names for the keyboard case.
