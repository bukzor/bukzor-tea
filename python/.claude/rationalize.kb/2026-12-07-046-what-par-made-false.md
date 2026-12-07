---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the owner's rulings, 2026-12-07; the criteria
  - python/.claude/rationalize.kb/2026-12-07-045-ninth-review.md # both passes: the findings, and the ordered list at the end, which is this unit's work
  - trash/045/ # the review's probes, each with its output
  - docs/dev/mealy-kernel/docs/tea-run.md # the kernel session's answer; read only
  - docs/dev/mealy-kernel/docs/tea-run.par_run_test.py # its test, kept to be lifted; read only
  - docs/dev/mealy-kernel/docs/tea-par.md # read only
  - python/tea/ # par.py, machine.py, host.py, run.py, monitor.py
  - python/traces.py
  - spec/README.md
---

# What `Par` made false, made true

**Parent:** [the plan](../rationalize.md) (forty-sixth)

## Problem Statement

A cold review (045) and the kernel session (`tea-run.md`), kept apart until
both had reported, agree that `Par`'s law holds exactly as the spec states
it. Between them they found what `Par` left false or unsaid around it. Do
the review's ordered list, all ten, by its numbers:

1. An event of a source, defined through places (in no place, or nested in
   places), so that "a subscription gives nothing at an event of none of
   its sources" is true of a placed subscription again; pinned by a test.
2. The run of a `Par` is its parts' runs side by side: lift the kernel's
   test into the suite, in this project's style, and state it in the spec
   if it is not stated.
3. The gap both found: a hand-written parent that holds a `Par` and causes
   events of its own has its results handed to every part beneath it, so
   "each part is given its own" is false of it. The coordinator's choice,
   between the kernel's rule and the review's weaker sentence: say what is
   true, with its condition in the sentence. Each part is given its own
   where nothing above it causes in no place; a parent with causes of its
   own is itself a part, `Par(own, Par(a, b))`. No premise is left that
   nothing states. If you can make the checker hold the condition at a fair
   price (a parent's causes all placed), probe it in `trash/046/` and say
   what it costs; build it only if it reads as well.
4. The equivalence: say what it compares and by what equality (sequences as
   sequences; `()` and `[]` differ), and drop or correct "no change to the
   parent's records", which the review refuted.
5. "What the formalization is owed", item 4: `Run` is not delayed feedback
   around the program at one tick per event, and its congruence is proved
   by the kernel session, directly. Say what is true, citing `tea-run.md`.
6. The nesting statement the review found wrong (`Par(a, Par(b, c))`: what
   `b` is given).
7. A program causes neither `Hold` nor `Show`: those are the pump's. Make
   the checker refuse it if the types can carry that at a fair price (the
   owner: an assertion or a silence the types could carry is "a poor-typing
   defect"); otherwise say it in the spec and at `Machine`.
8. At `Performs`: a hand-written one must keep "performing commutes with
   placing", and nothing checks it.
9. `Monitor`'s four declared type variables, which exist for one annotation
   in `traces.py`: remove the need, and them.
10. The plan's acceptance criteria 2 and 3 predate `Run` and `Par`: not
    yours (the plan is the coordinator's); write the two sentences you
    would put there in your Final report.

The traces under `spec/` should not change; if one does, stop and say why.
Score `python/tea` before and after with the scorer (`measure/README.md`;
read only).

Commits that each pass the checks: 1 and 2 each alone, then the sentences.
The record last. Do not push. In the Final report: the law and its
conditions as the spec now states them, in at most eight lines, since the
coordinator points the kernel at it.

**Scope (only these files):** `python/**` except `.claude/` (this file
excepted); `spec/**`; `trash/046/**` (untracked).

## Steps

## Decisions

## Open Questions

## Final report
