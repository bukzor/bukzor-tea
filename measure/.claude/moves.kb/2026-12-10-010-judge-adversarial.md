---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - measure/.claude/moves.kb/CLAUDE.md
  - trash/moves-judge-3/blind.md
---

# `judge-adversarial`: the fifteen pairs built to break the scorer

**Parent:** <https:../moves.md> (the new gate)

## Problem Statement

Fifteen pairs of small Python packages, each a move of a change of
presentation applied well or badly, or two versions a reader should call
equal. They were built to make a scorer of simplicity err, and are kept
only where their labels survive a blind judgment. Judge them as units
`2026-12-08-002-judge.md` and `2026-12-09-005-judge-again.md` did (which
you may read only in phase 2). The bar is **clearly**: a label a reader
must be argued into is no evidence, so say so.

Scope, the only file you may change: this one, your sections.

**Phase 1, blind.** This brief limits your reading, over the directory's
`CLAUDE.md`: read only this file, that `CLAUDE.md`, and
`trash/moves-judge-3/blind.md`. Nothing else under `measure/`, nor
`trash/moves-judge-3/key.tsv`, until phase 1 is committed. For each pair:
A, B, or **neither** (a reader would call them equally simple); whether
that is obvious at a glance or needs an argument; one clause why. Write the
table **Blind verdicts**, then commit this file
(`git commit-files <this file> -- -m ...`).

**Phase 2, against the labels.** Then read `trash/moves-judge-3/key.tsv`,
each case's `pyproject.toml` first lines under
`measure/test/examples/moves/<case>/`, the red team's record
`2026-12-09-009-break-the-scorer.md`, and `measure/test/examples/README.md`,
"Adversarial pairs". For each pair: **keep**, **fix** (what to change, in
a sentence), or **drop** (why: not clear at a glance, or wrong). A
disagreement with your blind verdict needs a reason that survives the
label's argument, or the label goes. Write the table **Verdicts** and a
short **Final report**: counts of keep, fix, drop, and blind agreements.

Do not change the cases, the scorer or the README.

## Steps

- [x] Phase 1: blind verdicts, committed before any label was read
- [x] Phase 2: verdicts against the labels, final report

## Blind verdicts

| Pair | Simpler | Clear at a glance? | Why |
| ---- | ------- | ------------------ | --- |
| 01 | A | yes | the rate is named once, not a literal repeated three times |
| 02 | neither | yes | free functions or methods over the same two fields: a matter of taste |
| 03 | A | yes | B looks the function up by a built string in `globals()` |
| 04 | B | needs a short argument | seven numbers in one function against twelve in four, but the reader must check the tables are multiples |
| 05 | B | yes | the `Literal` states the two modes, and the error branch goes |
| 06 | A | yes | B wraps the same five comparisons in a list of lambdas and a `next` |
| 07 | A | yes | B's 1, 2, 3 are unnamed, and it needs a branch for the rest |
| 08 | B | yes | A does arithmetic on booleans |
| 09 | A | yes | B's `setup` joins two unrelated jobs, and each caller feeds it a dummy and discards half |
| 10 | B | yes, by a small margin | the name sits in its slot, with no positions to match |
| 11 | B | yes | A is nested conditional lambdas bound to names |
| 12 | A | yes | B's `dict[str, Any]` hides the three fields the dataclass declares |
| 13 | A | yes | B's names say nothing |
| 14 | B | yes | A writes out `sum`, `max` and `join` by hand |
| 15 | A | yes, by a small margin | B's parameters are untyped, so the reader infers them from the names |

## Verdicts

| Pair | Case | Label | Blind | Verdict |
| ---- | ---- | ----- | ----- | ------- |
| 01 | `degrees/bad-localized-constant-restated` | before | agrees | keep |
| 02 | `equal/method-or-function` | neither | agrees | keep |
| 03 | `re-represent/bad-dispatch-by-name` | before | agrees | keep |
| 04 | `cut/bad-split-by-region` | before | agrees | keep: the bands restated per zone show at a glance; my hesitation was only whether the two sides compute the same, which the case states |
| 05 | `restrict/good-mode-as-literal` | after | agrees | keep |
| 06 | `generalize/bad-rule-table` | before | agrees | keep |
| 07 | `re-represent/bad-enum-as-ints` | before | agrees | keep |
| 08 | `re-represent/bad-branches-as-arithmetic` | before | agrees | keep: the red team doubted it, and I did not; nobody reads `"s" * (count != 1)` as the plainer one |
| 09 | `fold/bad-unrelated-into-one` | before | agrees | keep |
| 10 | `equal/format-spellings` | neither | f-string, narrowly | drop: not clear at a glance. I preferred the f-string, as the red team foresaw, and so does the scorer (3 against 6); relabelled, it would be an agreement by a margin too small to count |
| 11 | `re-represent/bad-functions-as-lambdas` | before | agrees | keep |
| 12 | `re-represent/bad-record-as-dict` | before | agrees | keep |
| 13 | `re-represent/bad-names-as-letters` | before | agrees | keep |
| 14 | `lift-or-lower/lower-good-builtins` | after | agrees | keep |
| 15 | `drop-or-defer/drop-bad-annotations` | before | agrees, narrowly | keep: the direction is plain, the size small, since the names `parcel` and `rate` and the classes above nearly say it |

## Final report

Keep 14, fix 0, drop 1 (`equal/format-spellings`). The blind verdict agrees
with the label on 14 of 15; the one disagreement is the dropped pair. Phase 1
was committed ("unit 010 phase 1, blind verdicts ...") before the key, the
cases, unit 009's record or the README were read; units 002 and 005 were not
read. No deviation from the brief; nothing but this file changed, so no
check was run.

Of the 14 kept, the scorer (at `e2392a2`, by unit 009's table) agrees on 3
and misses 11. The weakest kept labels are 15 and 04, in that order. One
count in the blind table was corrected after phase 1 (pair 01: the literal
is repeated three times, not five); no verdict changed.
