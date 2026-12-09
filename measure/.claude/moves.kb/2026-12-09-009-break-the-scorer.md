---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - measure/.claude/moves.kb/CLAUDE.md
  - measure/.claude/moves.md
  - measure/claims.md
  - measure/README.md
  - measure/test/examples/README.md
  - measure/src/moves.test.ts
---

# `break-the-scorer`: pairs built so the scorer gets them wrong

**Parent:** <https:../moves.md>

## Problem Statement

The owner, 2026-12-09: "i'm more concerned if you can build a 'clearly
wrong' move that scores well or vice versa" (the design ledger,
`measure/claims.md`: REAL_MOVES_DEMOTED, ADVERSARIAL). You are the red
team. Build small labelled pairs, in the form of the existing moves
examples (`measure/test/examples/moves/<move>/<slug>/{before,after}`, the
label on the first line of each case's `pyproject.toml`), of three kinds:

- a move a knowledgeable Python reader calls **clearly worse** at a glance,
  that the scorer scores lower (better);
- a move such a reader calls **clearly better**, that it scores higher;
- two versions such a reader calls **equal**, that it scores unequal
  (under `moves/equal/`).

"Clearly" is the bar: a pair needing an argument is no evidence, and a
judge will label each blind before the pairs are kept (a later unit).
Read the scorer's model and claims to find its blind spots, and attack
them. Some to start from, not to stop at: what costs nothing today (types
and classes, constants, comments, outside calls until LOOKUPS lands);
names hidden from the checker (`getattr`, strings, dicts of callables);
branches hidden in data (a table of lambdas); removability, which has no
term; what a function hands back (output), which nobody pays for; a
needless indirection the scorer may reward as a split.

Aim for 10 to 15 attempts across the moves. Keep every attempt whose label
you would defend at a glance, whichever way the scorer goes: a pair it
gets right is evidence too. Each case is as small as makes the point.

Scope: new case directories under `measure/test/examples/moves/` (never an
existing one), recorded by `pnpm run record:examples`; the "Moves" table of
`measure/test/examples/README.md`; `DISAGREE` in `measure/src/moves.test.ts`
(a miss enters with a one-line reason); and this file. Not the scorer, the
claims, or another unit's files. Unit 008 may change the scorer while you
work: before your final report, rebase on the latest, re-record, and report
agreement against the scorer at that commit.

## Steps

- [x] Read the model, claims and scorer (`columns.ts`, `parts.ts`) for blind spots
- [x] Write 15 attempts as cases; record; read the totals
- [x] Rebase on the latest (none newer than 30539dc; the scorer at e2392a2), re-record, `pnpm run check`; DISAGREE and the table
- [x] Final report; commit

## Decisions

- The pairs get their own table, "Adversarial pairs", under the README's
  "Moves": they are not yet judged, so the 24 of 26 stays as it was.
- A renaming to letters goes under `re-represent/`, since no move fits it
  better; its `before` is `equal/renamed`'s code, unchanged.
- Each pair holds one change. Where a move needed something more (the int
  statuses' `raise`), that is the least the meaning needs.

## Open Questions

- Weakest labels, for the judge: `equal/format-spellings` (a reader may
  prefer the f-string, and then the scorer agrees); `bad-branches-as-arithmetic`
  (some will read it as terse, not worse).
- Three of the bad sides draw checker warnings their befores do not
  (`reportAny`, `reportExplicitAny`, 19 × `reportMissingParameterType`): a
  signal the scorer drops, perhaps a cheap term.

## Final report

The scorer at e2392a2 (HEAD 30539dc). The cases are under
`measure/test/examples/moves/`; the table is in `measure/test/examples/README.md`,
"Adversarial pairs".

| case | label | before → after | | blind spot |
| --- | --- | --- | --- | --- |
| `generalize/bad-rule-table` | before | 5 → 4 | miss | branches in a table of lambdas |
| `re-represent/bad-dispatch-by-name` | before | 15 → 13 | miss | a name built as a string, `globals()` |
| `re-represent/bad-record-as-dict` | before | 14 → 6 | miss | fields as string keys |
| `re-represent/bad-enum-as-ints` | before | 11 → 6 | miss | constants: magic ints for an enum |
| `re-represent/bad-functions-as-lambdas` | before | 10 → 0 | miss | module-level code is no part |
| `re-represent/bad-branches-as-arithmetic` | before | 6 → 2 | miss | branches as arithmetic on bools |
| `re-represent/bad-names-as-letters` | before | 27 = 27 | miss | names never spelled |
| `degrees/bad-localized-constant-restated` | before | 6 → 3 | miss | constants: a named one inlined |
| `drop-or-defer/drop-bad-annotations` | before | 13 → 5 | miss | types cost nothing |
| `fold/bad-unrelated-into-one` | before | 8 = 8 | miss | removability has no term |
| `equal/method-or-function` | tie | 10 → 12 | miss | an annotation paid by one spelling |
| `equal/format-spellings` | tie | 3 → 6 | miss | outside calls: `str.format` a lookup |
| `lift-or-lower/lower-good-builtins` | after | 7 → 6 | hit | outside calls; narrowly, by `max` alone |
| `restrict/good-mode-as-literal` | after | 8 → 6 | hit | a stringly mode |
| `cut/bad-split-by-region` | before | 12 → 18 | hit | a needless split rewarded |

3 of 15 agree; 12 misses, each a todo in `DISAGREE`. `pnpm run check`: 561
tests, 0 fail, 15 todos (the 14 misses and `checker/excluded-file`).

What did not break: cases written as branches. A split that restates a
host's cases is paid by the paths, and a refused value is a path that goes.
Most misses have one root: what is outside a part, or the checker's view,
costs nothing (module-level lambdas and tables, inlined constants, string
keys, a built name, a dropped annotation). Untried: comments and docstrings,
and a function's output as its own term.
