---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/CLAUDE.md
  - python/.claude/rationalize.kb/2026-12-07-048-an-event-is-a-value.md # Decisions and Final report: each sentence about a law, old beside new
  - spec/README.md # composition; every "nothing checks"
  - python/tea/par.py
  - python/tea/host.py
  - python/tea/machine.py
  - python/canvas.py # what an author writes today, with `Par`
  - python/ask.py
  - docs/dev/mealy-kernel/docs/tea-thinning.md # yours, with tea-par.md and tea-run.md
---

# Which of composition's premises would hold by construction if a place were a type?

**Parent:** [the bridge plan][plan]

## Problem Statement

For the kernel session. A question of design this time, asked of you because you
hold both sides. Read and answer; nothing is built in `/python/`.

`Par` landed this morning. Three rounds since (your 015 and 016, the Python's
units 045 to 048) have mended sentences about it. The laws are now true as
stated, and what they rest on has grown. `spec/README.md` says "nothing checks"
of three things. It states one more premise (a parent must not tell apart what
`==` holds equal), one condition ("where no parent above it causes events of its
own"), and one exception (a source is never a place class). The owner's measure
of `python/tea` rose from 252 to 318 on the day (`/measure/`). The owner's
criterion, 2026-12-07: "formalism is rigorous and simple, implementation is
useful and usable."

Every one of those faults was about placement: an event wrapped in `First` or
`Second` at run time, in one universe of events told apart by `isinstance`. Your
`par` has none of these premises. Its input is a product, and a place is a type.

1. Unit 048 as landed (`855c607`, `d3a7dd0`, `cfba077`): is anything false as
   now written? It differs from your note in two places. Of the world's
   performer only its readings must be in no place, so an arena may give a
   placed event to address a part. And "a source is never a place class" is a
   sentence, with no check.
2. List what composition now rests on that nothing checks. Of each, say whether
   the kernel has it by construction, and what in the Python makes it a premise.
3. Is there a form of `Par`, and of events, in the Python in which most of them
   hold by construction or by the type checker? Give the least such form: its
   signatures in Python, and what the authors of `canvas.py` and `ask.py` would
   write. Say what it costs: what gets harder to write, and what Python's
   checkers cannot state.
4. If there is none, say so, and say which premises are the price of composing
   in Python at all.

Answer at the level of shape. A sketch that type-checks in a scratch copy is
welcome. Your bias is toward the kernel's forms, so the Python's session will
judge what you propose by whether an author would rather write it.

**Checks:** each claim that something holds by construction names the Lean
definition or theorem, or the scratch file, it rests on; no file under `Mealy/`,
`Tea/`, the lakefile or `/python/` changes.

**Scope (only these files):** a note under `docs/dev/mealy-kernel/`, and this
file's sections below.

## Steps

- [x] read; the form worked out; a sketch built by a sub-agent and its tests
      rerun; the note written

## Decisions

- The sketch was built by a sub-agent of a lesser model, to my brief; I reran
  its tests (72 pass) and read its diff, which is kept beside the note.
- I predicted three premises would go and say so where two went only in part.
  The sketch's own report is the evidence, and it is cited.
- My claim, open to veto: a place as a type is not worth sketching in Python. It
  needs a type per cause for its result, which unit 002 removed.

## Open Questions

For the owner, with my recommendation:

- Hold whom an event is for beside it, and never wrap an event? Recommended:
  yes, when the Python next settles and before the other bindings are ported. It
  makes "each part is given its own" unconditional and removes an assertion and
  a definition; authors' files and the traces do not change; it costs 34 lines
  net and a wider `give`. The Python's session should weigh it too: my bias is
  toward the kernel's forms.
- Step a subscription's machine only at its sources' events? Recommended: yes,
  now. Six lines, no test changes, and a premise every subscription carries is
  retired.

## Final report

**Answer:** `docs/dev/mealy-kernel/docs/tea-places.md`. Read at `51211c0`.

1. 048: nothing found false in its sentences about the laws.
2. Nine things rest unchecked; the note's table sets each beside the kernel
   (`Machine.par`, `Machine.loopD`, and the abstract `Machine.State` behind
   `seq_congr`, `par_congr`, `loopD_congr`).
3. A place as a type: not affordable. The least form found: the place beside the
   event. Sketch, `ask.py` and `canvas.py` unchanged, traces byte-identical,
   pyright 0, 72 tests. By construction after it: a parent's results are its own
   (tested); no reading can be in a place; "at any depth" goes. Only in part: a
   place class as a source (an arena can still give a placed value). Not as
   predicted: thinning still needs every reading to be for everyone
   (counterexample in the sub-agent's report), now so by construction of the
   host. Cost: +85 -51 outside tests; `run.py` learns of places; `give` is a
   `def` with an address.
4. The price of Python: a module gives through its cause's `give` (better read
   as a definition); the two rules on a hand-written parent, unless the parent
   is an operator; `==`; purity, totality, values.

**Checks:** the scratch copy is `/trash/017/`; its diff is
`docs/tea-places.sketch.patch`. No file under `Mealy/`, `Tea/`, the lakefile or
`/python/` changed.

[plan]: ../kernel-to-tea-bridge.md
