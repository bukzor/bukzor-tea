# Is the Python's `Par` the kernel's `par`?

> [!DRAFT] agent-authored 2026-12-07 by the kernel session, vetoable. An answer
> to
> `63c3c3e:docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/2026-12-07-014-is-par-the-kernels-par.md`.

Yes. The probe's `Par` is the kernel's `par` with one pure function before it
and one after, so its congruence is inherited and nobody has to prove a new law.

Read: the probe's tree `/trash/040/position/` (untracked; its report says it
copies `python/` and `spec/` at `897ea73`), with the repository at `a8c9a25`.
Nothing was added to the Lean library. The claim was checked by Lean 4.36.0 on a
scratch file, which is the appendix.

## The encoding

The kernel's `par` (`Mealy/Machine.lean`, `Machine.par`) steps both parts on
every tick. `Par` steps one part per message. They meet through one convention,
the ledger's EVENT_AS_OPTION: a part's input on a tick is "a message, or none",
and on "none" a part causes nothing and keeps its state.

In Python terms, give every tea machine one more input:

```python
def lifted_step(machine, state, message_or_none):
    if message_or_none is None:
        return state, Output((), machine.subscriptions(state), machine.view(state))
    return loop.step(machine, state, message_or_none)
```

Then `lifted_step(Par(a, b), ...)` is exactly this pipeline:

1. `route`, a pure function: `First(m)` becomes `(m, None)`, `Second(m)` becomes
   `(None, m)`, and `None` becomes `(None, None)`.
2. The kernel's `par` of the two lifted parts: each takes its half of the pair.
3. `merge`, a pure function of the two `Output`s: the causes of the first
   wrapped in `First` then those of the second wrapped in `Second`, the
   subscriptions likewise in `InFirst` and `InSecond`, and the views as a pair.

In the kernel's words: `arr route ⟫ (lift a ∥ lift b) ⟫ arr merge`. The
appendix's `par_is_par` proves the two sides equal on every input list.

## 1. The congruence a composite inherits

Call two tea machines of the same message, view and cause types equivalent, `≈`,
when both hold:

- at their first states, `subscriptions` and `view` give equal values;
- for every list of messages, calling `loop.step` down the list from the first
  state gives an equal `Output` (causes, subscriptions, view) at every call.

Their state types may differ. This is the kernel's trace equivalence
(`Machine.TraceEq`) of the lifted machines: the "none" input is what lets it see
the first state's subscriptions and view, which no call of `step` returns.

**Law.** If `a ≈ a'` and `b ≈ b'`, then `Par(a, b) ≈ Par(a', b')`.

It rests on `Machine.par_congr` and `Machine.seq_congr` (`Mealy/Machine.lean`):
`route` and `merge` are the same on both sides, and the middle is `par` of
equivalent parts. The appendix's `tea_par_congr` is that three-line proof. The
probe's report says the law holds "by construction", and that is right.

The same encoding covers a placed subscription's mealy machine in `par.py`. It
is a pure route (an event in its place becomes the value placed, an event in
another place becomes none, an event in no place is itself), then the inner
machine lifted, then a pure wrap. So a placed subscription is equivalent to
another whenever the subscriptions inside are.

## 2. View and subscriptions

The kernel's equivalence compares whatever the output type holds. So the view
and the subscriptions are carried by putting them in the output, which the
Python's `Output` already does.

For the law to hold, the composite's view and subscriptions must each be a
function of the parts' own views and subscriptions, and of nothing else of the
parts. `Par`'s are: a pair, and the two lists placed and joined. What breaks the
law is a composite that reads a part's state or a field outside the four
functions, as `Canvas` reads `self.help.bindings` (the probe's unsettled 5).

Two notes on the subscriptions' half:

- The Python compares subscriptions as values, so `a ≈ a'` asks for equal
  subscription values, not just ones that would give the same messages. The law
  holds for that stricter reading, and it is the one the pump uses.
- PART_DEMAND ("a parent's subscriptions hold each child's, translated, except
  what the parent supplies itself") is, for `Par`, an equality that `merge`
  defines: the composite holds exactly each part's, placed. It is not a premise
  of the law. The clause "except what the parent supplies" belongs to whatever
  wraps the `Par` (answer 4).

## 3. The host rule

The law above needs no premise about the host. It is about the pure machine, and
a host appears nowhere in it.

Two further statements do involve the host, and should be kept apart from it:

- **The world cannot tell the two composites apart.** Running `Par(a, b)` and
  `Par(a', b')` on the same host with the same script performs, holds and shows
  the same. The premise is that the pump and host touch the program only through
  its four functions, which `pump.py` does. It is the pump's own law, true of
  any two equivalent programs, composite or not. `Tea/LoopLaws.lean`,
  `machine_congr`, proves its like for the spec as it stood before `a577375`.
- **Each part is given its own.** This is what the two askers test, and it does
  need the host rule. The rule can be stated: _performing commutes with
  placing_. Whatever the host gives following `First(c)` is `First(e)` for an
  event `e` it would give following `c`, and it places nothing else. The probe's
  `Host.perform` does this once for every performer, so it is a property of the
  host library, not something each performer's author must keep. Another
  binding's host must implement the same rule, so it belongs in the spec.

  The law it buys is weaker than "a part in a `Par` behaves as it would alone".
  Unplaced events still reach both parts, and both parts' causes act on one
  world. What holds is: a part is handed what its own subscriptions give, of the
  unplaced events and of the events placed for it.

## 4. `seq` and `loopD`

- `seq` is a parent handing a part its messages and using what it returns within
  the same call, as `TwoClocks` in the probe wraps its `Par`. A parent that
  passes a part's state only back to that part's four functions, and never
  inspects or compares it, is such a context, so the law reaches through
  hand-written parents under that one rule and no second operator is needed yet.
- `loopD` is feedback inside a composite: one part's cause handed to a part as a
  message at a later call, kept meanwhile in the composite's state. Today that
  path exists only through the host, where the pump's queue is the register. The
  design leaves room for it as long as a composite's causes stay plain data that
  a wrapper may keep instead of passing out.

## On whether traces should erase placement

The probe's first unsettled point. The kernel's equivalence is between machines
of the same message and output types, and `Par` changes the canvas's message
type, so no reading of `≈` makes the old and new canvas equivalent as they
stand. The statement that is available keeps the translation explicit: the new
canvas, behind a pure function that places each old message and unplaces each
output, is equivalent to the old one. That is a `seq` with two `arr`s, and the
law above applies to it. Erasing placement inside `≈` would make every law carry
the erasure.

## Appendix: the scratch check

Run from `docs/dev/mealy-kernel/` as `lake env lean FILE`, Lean 4.36.0,
2026-12-07: no error; `tea_par_congr` depends on the axiom `propext` alone. The
file is not part of the build. `U` stands for a subscription, and a sum for
`First | Second`.

```lean
import Mealy.Machine
open Mealy Mealy.Machine

variable {M C U V M1 C1 U1 V1 M2 C2 U2 V2 : Type}

/-- A tea machine: `python/tea/machine.py`, `Machine`. -/
structure TeaM (M C U V : Type) where
  State : Type
  init : State
  update : State → M → State × List C
  view : State → V
  subs : State → List U

abbrev Out (C U V : Type) := List C × List U × V

/-- The loop's `step` (`python/tea/loop.py`), with one more input, "no message",
    which shows the subscriptions and the view, and changes nothing. -/
def TeaM.lift (T : TeaM M C U V) : Machine (Option M) (Out C U V) :=
  ⟨T.State, T.init, fun x s => match x with
    | none => (([], T.subs s, T.view s), s)
    | some m => (((T.update s m).2, T.subs (T.update s m).1, T.view (T.update s m).1),
                 (T.update s m).1)⟩

/-- The probe's `Par` (`trash/040/position/python/tea/par.py`). -/
def TeaM.par (a : TeaM M1 C1 U1 V1) (b : TeaM M2 C2 U2 V2) :
    TeaM (M1 ⊕ M2) (C1 ⊕ C2) (U1 ⊕ U2) (V1 × V2) where
  State := a.State × b.State
  init := (a.init, b.init)
  update s m := match m with
    | .inl m => (((a.update s.1 m).1, s.2), (a.update s.1 m).2.map .inl)
    | .inr m => ((s.1, (b.update s.2 m).1), (b.update s.2 m).2.map .inr)
  view s := (a.view s.1, b.view s.2)
  subs s := (a.subs s.1).map .inl ++ (b.subs s.2).map .inr

def inj : Option (M1 ⊕ M2) → Option M1 × Option M2
  | none => (none, none)
  | some (.inl m) => (some m, none)
  | some (.inr m) => (none, some m)

def merge : Out C1 U1 V1 × Out C2 U2 V2 → Out (C1 ⊕ C2) (U1 ⊕ U2) (V1 × V2)
  | ((c1, u1, v1), (c2, u2, v2)) =>
    (c1.map .inl ++ c2.map .inr, u1.map .inl ++ u2.map .inr, (v1, v2))

theorem par_is_par (a : TeaM M1 C1 U1 V1) (b : TeaM M2 C2 U2 V2) :
    (a.par b).lift ≈ ((arr inj).seq (a.lift.par b.lift)).seq (arr merge) :=
  TraceEq.of_map (fun s => (((), s), ())) rfl (by
    intro (s : a.State × b.State) x
    obtain ⟨s1, s2⟩ := s
    match x with
    | none => simp [TeaM.lift, TeaM.par, Machine.seq, Machine.par, arr, inj, merge]
    | some (.inl m) => simp [TeaM.lift, TeaM.par, Machine.seq, Machine.par, arr, inj, merge]
    | some (.inr m) => simp [TeaM.lift, TeaM.par, Machine.seq, Machine.par, arr, inj, merge])

theorem tea_par_congr {a a' : TeaM M1 C1 U1 V1} {b b' : TeaM M2 C2 U2 V2}
    (ha : a.lift ≈ a'.lift) (hb : b.lift ≈ b'.lift) : (a.par b).lift ≈ (a'.par b').lift :=
  ((par_is_par a b).trans
    (seq_congr (seq_congr (TraceEq.refl _) (par_congr ha hb)) (TraceEq.refl _))).trans
    (par_is_par a' b').symm
```
