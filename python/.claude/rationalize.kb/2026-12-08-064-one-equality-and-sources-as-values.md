---
managed-by: Skill(llm-subtask)
status: done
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

- [x] Copied `python/`, `spec/`, `measure/` at `03f2a64` to `trash/064/base/`; the run.py change landing meanwhile is not in it.
- [x] `trash/064/{base,E,S,S0}/`: each `python/hard_cases_test.py` (15 tests), all four checks pass, 148 tests each.
- [x] Speed (`trash/064/scratch/bench.py`), lines, scorer (built `measure/out`, read-only), trace diffs.

## Decisions

- E puts `encode`, `written`, `same` in `tea/core/written.py`. The core has to own the wire's encoding if the run is to compare by it.
- S derives `source(C)` from the class: bare name, plus `above` = the sources of its dataclass bases. Author-declared names would collide just the same and cost more to write. Performers keep their classes.
- S0 is not in the brief: the cheapest fix of CLASS_ON_WIRE. A class is written `{"Tick": null}` and read back as the class.

## Open Questions

- E refuses a float in any message or view at run time, traced or not. That decides the owner's open TODO (whole numbers bind only traces). It is the owner's to decide.

## Final report

Right / silently wrong / refused at run time (RT) / refused by the checker. "=" means as HEAD.

| hard case | HEAD | E | S | S0 |
|---|---|---|---|---|
| view goes `Flag(True)` to `Flag(1)` | wrong: 1 not shown | right | = | = |
| one subscription gives True, 1 at one event | wrong: given once | right | = | = |
| `Flag(1.0)` in that batch | run takes it; trace refused as written | RT | = | = |
| view `(1,2)` then `[1,2]` | re-shown (harmless) | right | = | = |
| event holding a list | RT | RT | RT | RT |
| two parts each define `Tick` | right | right | wrong: part 1 counts part 0's tick | right |
| that trace, read back | refused ("rename one") | = | = | = |
| one program holds both `Tick`s | right | wrong: one machine kept, given nothing | right | right |
| `Tock` held by `Each(Tick)`, trace replayed | right | right | right | right |
| `Each` read back, stepped | `TypeError`: totality breached | = | right | right |
| message holding a class | taken | taken | RT, as given | taken |
| ...its trace replayed | `TypeError` | = | n/a | right |

Every trace in all four trees was written, read back and replayed. S's checker refuses `Each[Tick](source(Poke))`. It passes `Each(Source("Tick"))` as any `Each[X]`.

| | HEAD | E | S | S0 |
|---|---|---|---|---|
| `tea/` lines, core/record/host | 761/377/445 | 837/348/445 | 829/376/446 | 761/380/445 |
| scorer total | 474 | 487 | 491 | 475 |
| trace lines changed (of 100) | | 0 | 38, bytes +25% | 38, bytes +5% |
| all six traces / canvas's two, ms | 2.3 / 0.85 | 6.1 / 1.9 | 4.8 / 1.55 | 2.3 / 0.85 |

E is slower because it encodes every message and held subscription. S is slower because `is_value` walks for classes.

The wire. S writes `{"Each": {"source": {"Source": {"name": "Ask", "above": []}}}}`. S0 writes `{"Each": {"source": {"Ask": null}}}`.

Spec sentences that change (`S:n` is a line at `03f2a64`):
- E, S:15: "compared by `==`, and hashable ... a run counts it once" becomes "compared as written (`same`)".
- E, S:101: "once, by `==` and hashing" becomes "once as written".
- E, S:234-240: "Equal is `==`, with sequences compared as sequences ... `≈` takes `True` for `1`" becomes "Equal is `same`", and the last sentence goes.
- E, S:675 and S:688: "what `==` holds equal" becomes "what `same` holds equal".
- E, S:540: "whole numbers only binds traces" becomes "binds every run".
- S, S:30: "A source is a class of events ... an instance of it" becomes "a value, `source(C)`: a name and the sources it is a kind of".
- S: S:85-90 (`Each(object)`) goes, with PLACES's "but for `object`".
- S, S:422: "`Each(Tick)` holds a source of `Tock`" becomes "`Each(source(Tick))` holds `source(Tock)`, whose `above` names it".
- S, S0, S:514 and S:523: "a class as its bare name ... read as its name, a string" becomes S's "no class", or S0's "`{name: null}`, read back as the class".

Would I take them? Judged by the owner's "classes invariantly" and "our own objects rather than types", and by the principles ledger:

1. EQUALITIES: take E, once the owner has ruled on fractions.
   - For: FOLD_KINDS (three equalities become one), LOUD_FAILURE (three silent faults fixed), and `True` against `1` as a TS or Lean binding has it.
   - The one new silent fault, two subscriptions written the same, is refused in a line ("rename one").
   - The 2.3x cost is the fast layer's (FORMAL_AND_FAST).
   - Strongest case against: the core takes on the record's encoding (LEVEL_OF_CONCERN), and every program is bound to what a trace can write.
2. CLASS_ON_WIRE, WRITABLE: take S0, not S.
   - S0 fixes `Each("Tick")` and makes WRITABLE hold by construction, for 3 lines and no speed cost. It keeps "classes invariantly" and `isinstance`.
   - S makes the author write `tea.Each(tea.source(Tick))`, against PROGRAM_IS_READER. It also makes two `Tick`s one source, so its `TypeIs` lies, against TYPES_CARRY_BOUNDS.
   - Strongest case against: only S puts "a kind of" (U_ABOVE) into data a binding reads. Under S0 that stays told.
3. TWO_CLASSES: neither tree makes it cheap.
   - On top of E+S0 it would need a first state and `step(state, event)` on `Subscription`, and a state per key in `Run`. `Latest` and `Placing` would go (about -30 lines). Every hand-written subscription would change (6 in tests), and no trace would.
   - Decline it now. Strongest case against declining: the Lean and the formal account already have it so.

Deviation: these sections are 76 lines, under the brief's 80 but over the protocol's 60.
