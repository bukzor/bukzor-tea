---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the owner's rulings, the last block; the criteria
  - python/.claude/rationalize.kb/2026-12-07-042-the-pump-cut-along-purity-probed.md # the probe: its Decisions, table and "Not settled"
  - trash/042/B/ # the form to land; trash/042/grain.py, the case that pins the grain
  - python/.claude/postbox/from/generalized-mvc-boss/001-the-pump-cut-scored.md # the scorer's reading of the probe
  - measure/README.md # how the scorer is run; read only
  - python/tea/pump.py
  - python/tea/loop.py
  - python/tea/host.py
  - python/tea/pump_test.py
  - spec/README.md
---

# The pump, cut along purity

**Parent:** [the plan](../rationalize.md) (forty-third)

## Problem Statement

> [!@bukzor] 2026-12-07: "What I care about: formalism is rigorous and
> simple, implementation is useful and usable."

And, to another session the same day: "Do we have an implementation of the
formally-defined pump? That's the thing to measure". And 2026-12-06: "at
the formal desciption, yes, the state is fully in the program, if you
include any/all subscription machines."

Land the probe's form B, improved, so that the formal description is one
runnable, pure thing and the pump is what is left:

- `Run`: a mealy machine over events, whose state is the program's with the
  machine of each subscription it holds, and whose step is the program's
  turn at an event (pump rules 2 and 5, and "held is one rule"). Pure.
- `Changes`: a mealy machine over outputs that gives `Hold` and `Show` as
  the sources named and the view change (rule 3's "what"). For outputs what
  `Sampled` is for inputs. **One class**, not the probe's `Changes` beside
  `Since`: the probe and the scorer both name the duplicate.
- The pump: the queue, a drain and its re-entry, failure, and performing
  each output in order (rules 1 and 4, and rule 3's "when").
- Drop what the probe left that does nothing: `Run.latest`'s `caused`, if
  nothing reads it.
- The word "level" leaves `tea/` and the spec's account of the pump, if it
  reads as well without (the owner, of level-inputs: "we're dropping
  'level' as a concept").

**The failure rule's grain moves to the event** (the coordinator's, [!DRAFT]
2026-12-07, vetoable; it rewords a draft of the coordinator's own, not the
owner's ruling, which stands: the pump fails loudly and takes nothing more).
A failed run stands at a whole event: say exactly what that means when the
program raises and when a performer raises, as the probe's `grain.py`
showed, and pin it with that case as a test.

The pure half is tested with no host; the tests that stay hosted are those
that need one. `ask.py`, `canvas.py` and the traces under `spec/` do not
change; if a trace changes, stop and say why.

**The spec** is rewritten to match in the same commits: "The loop", "The
pump", the failure rule, and "What the formalization is owed", which should
now say what `Run` and `Changes` are in the formalization's own terms (the
probe's paragraph: delayed feedback, since the set of machines changes; and
the congruence "if a ≈ a' then Run(a) ≈ Run(a')", stated, unproven).
`python/README.md`'s module list follows.

**Measure** before and after with the scorer (`measure/README.md`): the
totals, the heaviest part, and each part that moved, in your Final report.
The scorer is one input, not the judge: where a part's score rose, say what
the reader gets for it, or change the part. Do not edit `measure/`.

Judge the result by the owner's two sentences. In your Final report, say
plainly whether the formal description is now simpler to state than before
(put the two statements side by side, each in at most five lines), and
whether anything got worse for a program's or a host's author.

Commits that each pass the checks. The record last. Do not push: the
coordinator does.

**Scope (only these files):** `python/**` except `.claude/` (this file
excepted); `spec/**`; `trash/043/**` (untracked).

## Steps

## Decisions

## Open Questions

## Final report
