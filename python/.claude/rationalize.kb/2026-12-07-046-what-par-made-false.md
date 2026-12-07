---
managed-by: Skill(llm-subtask)
status: done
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

- [x] 1. An event of a source, through places; pinned in `tea/par_test.py`
      (red under the old definition: `trash/046/par_test_old_definition.py`).
- [x] 2. The run of a `Par`: the kernel's test lifted; owed item 6. Three
      mutations fail it; how often it reaches the hard cases:
      `trash/046/coverage.out`.
- [x] 3. The gap, said with its condition. The checker cannot hold it
      (`trash/046/parent.py`, `.out`).
- [x] 4, 5, 6: the spec. 7, built (probe: `trash/046/split/`,
      `hold_split.py`), with 8. 9. 10, below. Traces unchanged; record.

## Decisions

- 1: "of a source" now means in places too, so where a sentence meant
  `isinstance` (`Each`, `Sampled`) it says "of the class".
- 2: parts from `fixtures` (`tea/` imports nothing above it); seeded random
  lists, as the kernel's: exhaustive ones long enough to matter are too slow.
- 3: no type relates a machine's messages to its causes, so "a parent's
  causes all placed" cannot be checked at any price; the sentence carries it.
- 7: two performers, the program's and the world's, each handed only its
  own. Price: a parameter, a method, seven test call sites, +10 score.
- 9: `traced(path, name, program)` monitors the program itself, rather than
  the review's name beside a monitor of the same name; `ask.ASKER` and the
  canvas's outer monitor go.

## Open Questions

- The program's performer must have `ask`, never called. Left: all have one.

## Final report

Checks: pyright 0, ruff, format, 61 passed. Traces byte-identical; wire
unchanged. Score 426 -> 447: +18 is `TimesPokesOnceTicked` moved from a test
into `fixtures`, +10 the host's second performer, -10 `Monitor`.

Deviations: 7 built, not said: `Host(program, performer, world)` (the
TypeScript host owes the same split). Not lifted: the kernel's gap test.

The law and its conditions, as the spec states them:

- `a ≈ a'`: equal first subscriptions and views, and equal `Output` at each
  call over any messages, by `==`, sequences as sequences. Records may differ.
- `a ≈ a'`, `b ≈ b'` => `Par(a, b) ≈ Par(a', b')` (inherited, `tea-par.md`);
  `a ≈ a'` => equal runs (`runOf_congr`, `tea-run.md`).
- `Par(a, b)`'s run is `a`'s and `b`'s side by side (owed 6; tested).
- Each part is given what follows its own causes and no other part's; where
  no parent above it causes events of its own, nothing else. Rests on
  performing commuting with placing; a hand-written `Performs` must keep it.

Criteria, as I would write them:

2. Run a program: the loop's pure `step`; `Run`, a pure mealy machine over
   events that steps the subscriptions' machines and calls `step`;
   `Changes`; and the pump, which queues, performs `Hold` and `Show` before
   what each call caused, and fails loudly. Starting is an event, `Started`.
3. Hold the two example programs, each readable beside `spec/`: `ask.py`, a
   cause whose result is an event it holds, two of them side by side by
   `Par`; and `canvas.py`, a clock and a help by `Par` behind a hand-written
   keymap, the time read with `Sampled`.
