---
managed-by: Skill(llm-subtask)
status: open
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
- [ ] Phase 2: verdicts against the labels, final report

## Blind verdicts

| Pair | Simpler | Clear at a glance? | Why |
| ---- | ------- | ------------------ | --- |
| 01 | A | yes | the rate is named once, not a literal repeated five times |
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

## Final report
