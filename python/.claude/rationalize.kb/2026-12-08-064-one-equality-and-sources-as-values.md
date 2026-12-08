---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # "From the reconciled account"; "The owner's rulings" on subscriptions as classes and as objects; "Vetoable, not waiting", items 3, 16
  - docs/dev/formalization.md # NOT_SIMPLE's EQUALITIES, TWO_CLASSES, CLASS_ON_WIRE; UNDETERMINED's U_EQUAL, U_ABOVE; RECORD's WRITABLE and FAITHFUL_EQ; read only
  - python/docs/dev/claims.kb/design.md # read principles/, and architecture/an-event-is-a-value-of-its-own-class.md, a-subscription-is-a-mealy-machine.md
  - python/tea/core/ # machine.py (is_value, refuse_unless_class_of_events), run.py, changes.py, sampling.py, par.py
  - python/tea/record/ # wire.py, trace.py
  - spec/README.md # equality, the wire, "a kind of tick"
---

# One equality, and a source as a value: probed

**Parent:** [the plan](../rationalize.md) (sixty-fourth)

## Problem Statement

The reconciled account (`/docs/dev/formalization.md`, NOT_SIMPLE) lists
three statements that are not simple, each with a simpler one and its
price. They touch the same code, so they are probed together. This is a
probe: nothing in the real tree changes but this file. Build full copies
of `python/` and `spec/` at `HEAD` under `trash/064/`, each passing its
checks, and try to break each.

1. EQUALITIES, with U_EQUAL. Three equalities are in use: Python's `==`
   with hashing, in the run and in `Changes`; `==` "with sequences compared
   as sequences", in the spec's `≈`; and `same`, in traces. They cross at
   `True` and `1`, at a tuple and a list, and at two classes of one bare
   name. Simpler: one, the wire's, which is `=` on what a value is written
   as. Build `E/`: the run and `Changes` compare by it. What does it cost
   (speed on the canvas's traces, lines, the scorer), what does an author
   see, and does `True` beside `1` now behave as a binding in another
   language would?
2. CLASS_ON_WIRE, with U_ABOVE and WRITABLE. A class is written as a
   string, so reading a trace builds `Each("Tick")`, which cannot step;
   the refusal of a class that is no class of events admits every string;
   and which class is above which ("a `Tock` is a kind of tick") is in no
   vocabulary. Simpler: a source is a value of the library's own, with a
   name. The owner's words bear both ways (the plan, "The owner's rulings":
   "classes invariantly", then "I suspect we might should use our own
   objects rather than types"). Build `S/`: what does an author write for
   `tea.Each(Tick)` and for a kind of tick; what happens to `isinstance`
   as the gate; is a message that holds a class refused as it is given
   (WRITABLE); what does the wire become?
3. TWO_CLASSES. A subscription is its own machine at its first state, so
   one with a state is two classes (`Sampled` and `Latest`, `InPlace` and
   `Placing`). Simpler in the formal account: a first state and a step
   beside the key. Do not build it unless 1 or 2 makes it nearly free; say
   what it would cost on top of the tree you would take.

Hard cases, as tests in each tree: `True`, `1` and `1.0` as fields of one
event class given in one batch; a tuple and a list; two parts that each
define `Tick`; a subclass of an event class held by `Each` of its parent;
a trace of each, written, read back and replayed; a message holding a
class.

Report, at most 80 lines: a table of the trees by the hard cases (right,
refused by the checker, refused at run time, silently wrong), with `HEAD`
as a column; for each tree the lines in `tea/` by layer, the scorer
(`measure/`, read only), trace lines changed by file, the spec sentences
that change, old beside new. Then, for each of the three, whether you
would take it, by the owner's two sentences and the principles ledger, and
the strongest case against. Commit this file only; do not push.

**Scope (only these files):** this file; `trash/064/**` (untracked).

## Steps

## Decisions

## Open Questions

## Final report
