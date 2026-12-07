import Mealy.Machine
open Mealy Mealy.Machine

variable {E M C K V R : Type} [DecidableEq K]

/-- A tea machine: `python/tea/machine.py`, `Machine`. `K` is a subscription. -/
structure TeaM (M C K V : Type) where
  State : Type
  init : State
  update : State → M → State × List C
  view : State → V
  subs : State → List K

abbrev Out (C K V : Type) := List C × List K × V

/-- The loop's `step` (`python/tea/loop.py`), with one more input, "no message",
    which shows the first state's subscriptions and view and changes nothing. -/
def TeaM.lift (T : TeaM M C K V) : Machine (Option M) (Out C K V) :=
  ⟨T.State, T.init, fun x s => match x with
    | none => (([], T.subs s, T.view s), s)
    | some m => (((T.update s m).2, T.subs (T.update s m).1, T.view (T.update s m).1),
                 (T.update s m).1)⟩

/-- Everything of `Run.step` (`python/tea/run.py`) that is not the program:
    `R` is the machines of the subscriptions held. -/
structure Driver (E M K R : Type) where
  /-- The machines of the first state's subscriptions, each at its first state. -/
  first : List K → R
  /-- The subscriptions whose machines `R` holds. -/
  held : R → List K
  /-- Rule 2: at an event, each message the machines give, once, with its givers. -/
  offers : R → E → List (M × List K)
  /-- Rule 5: the machines kept and started, given what is held after the turn. -/
  next : R → E → List K → R

/-- One message's turn: skipped if no subscription that gave it is still held. -/
def give (T : TeaM M C K V) :
    T.State × List K × List (Out C K V) → M × List K → T.State × List K × List (Out C K V)
  | (s, held, outs), (m, givers) =>
    if givers.all (fun k => !held.contains k) then (s, held, outs)
    else ((T.update s m).1, T.subs (T.update s m).1,
          outs ++ [((T.update s m).2, T.subs (T.update s m).1, T.view (T.update s m).1)])

/-- `Run(program)`: a mealy machine over events, giving each call's output. -/
def runOf (D : Driver E M K R) (T : TeaM M C K V) : Machine E (List (Out C K V)) :=
  ⟨T.State × R, (T.init, D.first (T.subs T.init)), fun e st =>
    let r := (D.offers st.2 e).foldl (give T) (st.1, D.held st.2, [])
    (r.2.2, (r.1, D.next st.2 e r.2.1))⟩

/-- One message's turn keeps related states related, and `held`, `outs` equal. -/
theorem give_rel {a a' : TeaM M C K V} (Rel : a.State → a'.State → Prop)
    (hS : ∀ s s', Rel s s' → ∀ x,
      (a.lift.step x s).1 = (a'.lift.step x s').1 ∧ Rel (a.lift.step x s).2 (a'.lift.step x s').2)
    (s : a.State) (s' : a'.State) (held : List K) (outs : List (Out C K V))
    (p : M × List K) (hr : Rel s s') :
    Rel (give a (s, held, outs) p).1 (give a' (s', held, outs) p).1 ∧
      (give a (s, held, outs) p).2 = (give a' (s', held, outs) p).2 := by
  obtain ⟨m, givers⟩ := p
  have hm := hS s s' hr (some m)
  simp only [TeaM.lift, Prod.mk.injEq] at hm
  obtain ⟨⟨hc, hk, hv⟩, hR⟩ := hm
  simp only [give]
  split
  · exact ⟨hr, rfl⟩
  · exact ⟨hR, by rw [hc, hk, hv]⟩

/-- The fold of `give` over the offers keeps related states related. -/
theorem foldl_give_rel {a a' : TeaM M C K V} (Rel : a.State → a'.State → Prop)
    (hS : ∀ s s', Rel s s' → ∀ x,
      (a.lift.step x s).1 = (a'.lift.step x s').1 ∧ Rel (a.lift.step x s).2 (a'.lift.step x s').2)
    (ps : List (M × List K)) :
    ∀ (s : a.State) (s' : a'.State) (held : List K) (outs : List (Out C K V)), Rel s s' →
      Rel (ps.foldl (give a) (s, held, outs)).1 (ps.foldl (give a') (s', held, outs)).1 ∧
        (ps.foldl (give a) (s, held, outs)).2 = (ps.foldl (give a') (s', held, outs)).2 := by
  induction ps with
  | nil => intro s s' held outs hr; exact ⟨hr, rfl⟩
  | cons p ps ih =>
    intro s s' held outs hr
    obtain ⟨h1, h2⟩ := give_rel Rel hS s s' held outs p hr
    simp only [List.foldl_cons]
    have e : give a' (s', held, outs) p
        = ((give a' (s', held, outs) p).1, (give a (s, held, outs) p).2) := by rw [h2]
    rw [e]
    exact ih _ _ _ _ h1

/-- If `a ≈ a'` then `Run(a) ≈ Run(a')`, whatever the subscriptions' machines do. -/
theorem runOf_congr (D : Driver E M K R) {a a' : TeaM M C K V}
    (h : a.lift ≈ a'.lift) : runOf D a ≈ runOf D a' := by
  obtain ⟨Rel, h0, hS⟩ := (bisim_iff_traceEq _ _).2 h
  have hsubs : ∀ s s', Rel s s' → a.subs s = a'.subs s' := fun s s' hr => by
    have hn := (hS s s' hr none).1
    simp only [TeaM.lift, Prod.mk.injEq] at hn
    exact hn.2.1
  refine Bisim.sound ⟨fun st st' => Rel st.1 st'.1 ∧ st.2 = st'.2,
    ⟨h0, congrArg D.first (hsubs _ _ h0)⟩, ?_⟩
  intro st st' ⟨hr, hq⟩ e
  obtain ⟨s, q⟩ := st
  obtain ⟨s', q'⟩ := st'
  simp only at hr hq
  subst hq
  obtain ⟨h1, h2⟩ := foldl_give_rel Rel hS (D.offers q e) s s' (D.held q) [] hr
  simp only [runOf]
  rw [← h2]
  exact ⟨rfl, h1, rfl⟩

#print axioms runOf_congr
