---
managed-by: Skill(llm-subtask)
status: done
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

- [x] Read the brief, its required reading; `python/`, `spec/` equal 042's base.
- [x] Measure before (`34c6fe3:python/tea`), into `trash/043/`.
- [x] "Changes, one mealy machine over outputs, gives Hold and Show": `Changes`
      one class; "level" leaves `tea/` and the spec. 47 pass; traces equal.
- [x] "the pump cut along purity: a pure Run, ...": `run.py`; the grain test,
      red on the old pump in both cases; tests split; spec; README. 48 pass.
- [x] Measured after; this record.

## Decisions

- `Changes` holds the last output's `Hold` and `Show`, not the output: `Output`
  is invariant (3.13 dataclasses get `__replace__`), and they are all it reads.
  It is not a `Mealy`: that steps at any event, and it at outputs only.
- `Run` holds the program, its state and the machines; what it holds is the
  machines' keys, so the probe's `latest` goes whole, `caused` with it. `begin`
  gives the first output beside the run (tea-par's `≈` sees it too). The pump
  keeps the outputs it has yet to perform, the first among them: no first-drain
  case, and no re-stepping `Changes` at every drain as the probe did.
- The grain test has its own program, `DoublesTicks`; one raising performer
  serves both cases. The probe's dropped case stays dropped (its reasons).

## Open Questions

1. The scorer counts `fixtures.FirstDoubled` (+21), shared test support moved
   out of a test file. Not a cost of the design.

## Final report

Checks pass at each commit (47, then 48: the grain test in, the probe's
duplicate case out). Traces byte-equal; the wire is unchanged. No deviation.

Scorer, `34c6fe3` to now: total 347 to 370, 349 less `FirstDoubled`; heaviest
`Pump.__init__`, 30 to 25. Moved: `apply` 14 goes; `take` 14 to 6; new
`Changes.step` 11 (`apply` was 14), `Run.step` 9, `perform_unperformed` 5,
`begin` 4. The probe's B scored 382. What rose buys a turn and a `Changes`
each tested alone: 8 run cases with no host, 2 changes cases with no program.

Simpler to state? Yes. Before, the turn existed only inside `Pump.take`:

> The pump holds state, latest, applied, machines, queue, failure. At each
> event: step the machines; per message still held, `step`, `apply` (Hold/Show
> if changed), perform its causes; then keep or start the machines.

After, the formal part stands alone and pure:

> `Run(p)`: state (s, machines). At e: step each machine; give each message
> once while a giver is held, by `step`, giving each `Output`; keep or start
> the machines. `begin(p)` = (run, first output). `Changes`: gives `Hold`,
> `Show` of what differs from the last. A pump performs, per output in order,
> `Changes` then its causes.

Worse for an author? A program's: nothing (`tea.py`, `ask.py`, `canvas.py`
unchanged). A host's: `Hold`, `Show` now come from `tea.changes`; and when a
program raises, its event's earlier causes go unperformed (all or nothing).
