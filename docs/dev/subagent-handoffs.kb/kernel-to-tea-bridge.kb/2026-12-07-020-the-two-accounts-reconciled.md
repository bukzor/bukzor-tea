---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/CLAUDE.md
  - docs/dev/formalization.kb/CLAUDE.md
  - docs/dev/formalization.kb/from-the-code.md # read both accounts whole before any source
  - docs/dev/formalization.kb/from-the-intent.md
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/2026-12-07-018-the-python-formalized-from-its-code.md # what that agent could and could not open; its Final report
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/2026-12-07-019-the-design-formalized-from-its-intent.md # the same
  - trash/bridge-020/base/python/ # the code and its tests as both accounts read them (`c3f1f4d`): the first account's evidence
  - trash/bridge-020/base/spec/ # the second account's evidence, with the two below
  - python/.claude/rationalize.md # "The owner's rulings, 2026-12-06" and "Vetoable, not waiting"
  - docs/dev/mealy-kernel/Mealy/ # Machine.lean, Equiv.lean, MachineLaws.lean first
  - docs/dev/mealy-kernel/docs/ # tea-par.md, tea-run.md, tea-thinning.md, tea-places.md, tea-view-inputs.md: what the kernel session proved of the Python, which neither account opened
  - docs/dev/claims.kb/generalized-mvc.md # CARES, COMPOSE_OPERATION and what is under it, PYTHON_PRICE, PLACE_BESIDE, VIEW_INPUTS_UNPLACED
  - python/.claude/rationalize.kb/2026-12-07-057-counter-plus-http.md # Open Questions: what Elm's counter and HTTP example found, built while the two accounts were written
  - python/.claude/rationalize.kb/2026-12-07-059-views-in-their-places-with-the-walk-kept-once.md # Final report: the change chosen from it, which lands while you work
---

# The two accounts reconciled into one

**Parent:** [the bridge plan][plan]

## Problem Statement

Two agents each wrote a formal account of the design, at once and blind to
each other: one from the Python's code and tests alone, the other from the
owner's words, `/spec/` and the kernel's `Mealy/` alone. The plan's section
"The formalization at the handover" says why. Reconcile them into one account,
`docs/dev/formalization.md`, which the ledger, the Lean and the TypeScript are
then rewritten from. The owner's measure of it: "formalism is rigorous and
simple, implementation is useful and usable."

Both accounts describe the tree at `c3f1f4d`, which is extracted for you at
`trash/bridge-020/base/`. Check them against that copy, since the live
`/python/` and `/spec/` move while you work (5, below).

Read both accounts whole before you open any source, and sort every claim of
either:

- Both make it. It stands on two kinds of evidence. Where they state it
  differently, the difference is the finding: open the sources and say which
  is right.
- Only the code's account makes it. Either the spec is silent on something
  the design needs, or the code holds an accident. Say which, and why.
- Only the intent's account makes it. Either the code falls short, or the
  spec says more than the owner asked. Show a shortfall by a script under
  `trash/bridge-020/` that prints the difference.

Neither account opened the kernel session's four notes, which hold what is
proved of the Python and by which scratch Lean file. Check each account's
laws against them, and rerun each scratch file a law's "proved" rests on (the
note says how).

Then write the one account, as a claim ledger (`Skill(llm-claims)`, with
`Skill(formalize)` for its bar), nested by theory:

1. The things and the operations, each as a set or a function with its
   signature, and each stated over the kernel's `Machine` where it is one of
   the kernel's operations.
2. The laws, each in full with its premises and its standing: proved (the
   theorem, by file and name), tested (the test, by name), a premise nothing
   checks, or owed.
3. What is undetermined, and whether a binding must be told.
4. What is not simple, most costly first: each statement made by cases,
   conditions or exceptions, with the simpler statement there would be and
   what it would cost the Python.
5. How an event reaches its part. At `c3f1f4d` an input a part's view names
   is not placed (the ledger's VIEW_INPUTS_UNPLACED). The Python's session
   has chosen the mend, from two probes and the kernel's answer reached
   blind: `Par` shows each part's view in its place, and one method is the
   placing rule for a view and a cause alike (its plan's "Vetoable, not
   waiting", item 20). It lands in `/python/` and `/spec/` while you work.
   So when 1 to 4 are written of `c3f1f4d`, read what landed
   (`git log c3f1f4d..HEAD -- python spec`) and restate the claims it
   touches as of HEAD: the law ("what follows a part's output is given in
   its place"), the premise it leaves unchecked, and how a trace's names
   are read. The kernel session advises stating the law as the map of a
   view's inputs, of which the landed form is one implementation: say
   whether the account does. If nothing has landed by then, state those
   claims from unit 059's record and mark each `(todo)`. The place held
   beside the event (PLACE_BESIDE) is declined: say in one claim what it
   would have bought, for a port's author who thinks of it.

Write the mathematics in plain text, not in Lean and not in Python. The owner
reads Python fluently and does not read Lean. At most 400 lines.

What you find wrong outside your scope goes in the Final report, sorted by
whose it is: the Python's session (a fault in the code; a sentence of the
spec that is false, or silent where the design needs it), the kernel session
(a law to prove, or one proved only in scratch), the coordinator (a claim of
the ledger this contradicts).

**Checks:** every claim of either account is accounted for, and the Final
report gives the count of each kind. Every fault claimed of the code has a
script under `trash/bridge-020/` that shows it. From
`trash/bridge-020/base/python/`, `uv run basedpyright && uv run pytest -q`
pass (90 tests). You change nothing under `/python/`, `/spec/` or
`docs/dev/mealy-kernel/`. The Final report names the commit the account is
of.

**Scope (only these files):** `docs/dev/formalization.md`; `trash/bridge-020/**`
(untracked); this file's sections below. The two accounts are frozen.

## Steps

- [x] Both accounts whole, then the sources; each script and Lean file rerun
- [x] Every claim of either sorted, each difference and fault shown by a script
- [x] The account: 1 to 4 of `c3f1f4d`; 5 of what landed; checks; commit
- [x] Brought up to the kernel's build; restated for the row of machines; and
      restated for the Python at `3cab9bb` (the additions below)

## Decisions

- Sorted into more kinds than the brief's, as each of its splits lacked an
  outcome: the spec says it and the intent's account left it out; a corollary;
  true of the code, unsaid by its account. `trash/bridge-020/sorting.tsv`.
- A standing the brief lacks: **script**, run by no test, under `trash/`.
- A program is one machine, `obs P`, with one more input, "nothing" (OBS).
- 5 is stated as the map of a view's inputs (VIEW_MAP), as the kernel session
  advises, with the landed form (VIEWS_PLACED) one way to keep it.

## Open Questions

- For the owner, the account's OWNER: ONE_LAYER, KINDS_DIFFER and WITNESS.
- Unread: the Python's design ledger (`python/docs/dev/claims.kb/`).

## Final report

`docs/dev/formalization.md`. The code's 84: 14 headings, 43 both make, 11 both
differ on, 5 the spec says, 3 it is silent on, 3 corollaries, 5 accidents. The
intent's 71: 9 headings, 5 the owner's, 34 both, 7 differing, 12 true of the
code, 1 shortfall, 3 for the owner. Nothing of mine is under `/python/`,
`/spec/`, `docs/dev/mealy-kernel/` or the accounts.

**2026-12-08, brought up to the kernel's build**: RUN_TERM's `?+` closed; BUILD
new. **Restated for the row of machines** (`aabeb8b`): PAR_ASSOC's exception
survives flattening (`row.py`); each finding gained "Chosen"; no label went.

**2026-12-08, restated for the Python at `3cab9bb`** (by way of `7876410` and
`234ad32`) and the kernel's build at `d67fcf3`. 399 lines; `check.py` clean.

- A deviation. The brief has the Lean's run as the old rule's; the kernel
  landed the new one meanwhile (`f3815ea`). So no claim says "of the old rule":
  each name cited prints its axioms in a clean build of `d67fcf3`
  (`trash/bridge-020/kernel-d67fcf3/`). Owed, in LEAN_OWES: its replay agrees
  with held-again's two traces as of `234ad32` (17 of 17 records each) and not
  as of `3cab9bb` (13 of 17: the wire's class); five traces; TRACE_IS_RUN;
  `smp` and the spec's item 7.
- A finding, in HOLD_SOUND. Item 7's stream repeats a reading where two events
  have none of `D` between, so it is no thinning as item 1 or `Tea.Thins` words
  one. `Sampled` gives the same there (D:HOLD_SOUND).
- Labels. New: LAYERS. None went or was renamed. Restated, by unit: RUN,
  RUN_TERM, GATE, U_REHELD (065); TRACE, TRACE_IS_RUN, WITNESS, U_MOMENTS,
  ERASE, NAMES_BY_PLACE (067); SOURCE, SUB, SAMPLED, INPLACE, PUMP, HOLD_SOUND,
  DENSE, ONE_LAYER, KINDS_DIFFER, U_UNHELD, U_FAILED (063); WIRE, ROUND_TRIP,
  WRITABLE, CLASS_ON_WIRE, EQUALITIES, U_EQUAL, U_ABOVE, TWO_CLASSES (064);
  BUILD, LEAN_OWES. THINNING stands: the spec's item 1 did not change.
- 064, checked at the commit: a class read back steps, and a trace holding one
  replays (D:WRITABLE); the plan's item 30 says the rest as it was relayed.
- Cut to fit: `018:` and `019:`, which no claim cites now (ROUND_TRIP is rerun,
  117 records); "feasible"; two lemmas of THINNING; what PAR_TERM's `route` and
  `merge` do. Scripts: `trash/bridge-020/at-3cab9bb/`.

[plan]: ../kernel-to-tea-bridge.md
