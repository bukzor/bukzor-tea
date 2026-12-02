import Mealy.Equiv

/-! # Laws

Workflow: state, test, prove. `docs/laws.md` tracks the status of each.

Every proof here has the same shape: give the state of the right-hand side as
a function of the state of the left-hand side (`TraceEq.of_map`), then let
`simp` unfold one step of each. -/

namespace Mealy.Machine

variable {a a' b b' c d s s' t : Ty}

/-! ## Category -/

theorem seq_assoc (m : Machine a b) (n : Machine b c) (p : Machine c d) :
    (m ⟫ n) ⟫ p ≈ m ⟫ (n ⟫ p) :=
  TraceEq.of_map (fun s => (s.1.1, (s.1.2, s.2))) rfl
    (by intro s x; simp [step] <;> rfl)

theorem id_seq (m : Machine a b) : idm ⟫ m ≈ m :=
  TraceEq.of_map (fun s => s.2) rfl
    (by intro s x; simp [step, idm, Fn.eval] <;> rfl)

theorem seq_id (m : Machine a b) : m ⟫ idm ≈ m :=
  TraceEq.of_map (fun s => s.1) rfl
    (by intro s x; simp [step, idm, Fn.eval] <;> rfl)

/-! ## Pure parts fuse -/

theorem arr_seq_arr (f : Fn a b) (g : Fn b c) :
    Machine.arr f ⟫ Machine.arr g ≈ Machine.arr (.comp f g) :=
  TraceEq.of_map (fun _ => ()) rfl
    (by intro s x; simp [step, Fn.eval] <;> rfl)

theorem arr_par_arr (f : Fn a b) (g : Fn c d) :
    Machine.arr f ∥ Machine.arr g ≈ Machine.arr (Fn.prodMap f g) :=
  TraceEq.of_map (fun _ => ()) rfl
    (by intro s x; simp [step, Fn.eval, Fn.prodMap] <;> rfl)

theorem arr_ext (f g : Fn a b) (h : f.eval = g.eval) : Machine.arr f ≈ Machine.arr g :=
  TraceEq.of_map (fun _ => ()) rfl
    (by intro s x; simp [step, h] <;> rfl)

/-! ## Parallel composition -/

theorem exchange (m : Machine a b) (m' : Machine b c) (n : Machine a' b') (n' : Machine b' d) :
    (m ∥ n) ⟫ (m' ∥ n') ≈ (m ⟫ m') ∥ (n ⟫ n') :=
  TraceEq.of_map (fun s => ((s.1.1, s.2.1), (s.1.2, s.2.2))) rfl
    (by intro s x; simp [step] <;> rfl)

/-! ## Feedback -/

theorem loop_tighten_left (h : Machine a' a) (i : s.denote)
    (f : Machine (.prod a s) (.prod b s)) :
    h ⟫ Machine.loopD s i f ≈ Machine.loopD s i ((h ∥ idm) ⟫ f) :=
  TraceEq.of_map (fun st => (st.2.1, ((st.1, ()), st.2.2))) rfl
    (by intro st x; simp [step, idm, Fn.eval] <;> rfl)

theorem loop_tighten_right (h : Machine b b') (i : s.denote)
    (f : Machine (.prod a s) (.prod b s)) :
    Machine.loopD s i f ⟫ h ≈ Machine.loopD s i (f ⟫ (h ∥ idm)) :=
  TraceEq.of_map (fun st => (st.1.1, (st.1.2, (st.2, ())))) rfl
    (by intro st x; simp [step, idm, Fn.eval] <;> rfl)

theorem loop_merge (i : s.denote) (j : t.denote)
    (f : Machine (.prod (.prod a s) t) (.prod (.prod b s) t)) :
    Machine.loopD s i (Machine.loopD t j f)
      ≈ Machine.loopD (.prod s t) (i, j) (.arr Fn.assocL ⟫ f ⟫ .arr Fn.assocR) :=
  TraceEq.of_map (fun st => ((st.1, st.2.1), ((), (st.2.2, ())))) rfl
    (by intro st x; simp [step, Fn.eval, Fn.assocL, Fn.assocR] <;> rfl)

/-- State re-encoding: store `e r` in place of `r`. Only `d ∘ e = id` is
    needed, so the new register type may be larger than the old one. -/
theorem loop_reencode (e : Fn s s') (d : Fn s' s) (hd : ∀ x, d.eval (e.eval x) = x)
    (i : s.denote) (f : Machine (.prod a s) (.prod b s)) :
    Machine.loopD s i f
      ≈ Machine.loopD s' (e.eval i) ((idm ∥ .arr d) ⟫ f ⟫ (idm ∥ .arr e)) :=
  TraceEq.of_map (fun st => (e.eval st.1, (((), ()), (st.2, ((), ()))))) rfl
    (by intro st x; simp [step, idm, Fn.eval, hd] <;> rfl)

/-! ## Registers -/

theorem delay_par_delay (i : s.denote) (j : t.denote) :
    delay s i ∥ delay t j ≈ delay (.prod s t) (i, j) :=
  TraceEq.of_map (fun st => ((st.1.1, st.2.1), ())) rfl
    (by intro st x; simp [step, delay, Fn.eval, Fn.swap] <;> rfl)

/-- Retiming: a register moves across a pure function if its initial value
    moves with it. Exact: no output is shifted. -/
theorem retime (f : Fn a b) (v : a.denote) :
    delay a v ⟫ Machine.arr f ≈ Machine.arr f ⟫ delay b (f.eval v) :=
  TraceEq.of_map (fun st => ((), (f.eval st.1.1, ()))) rfl
    (by intro st x; simp [step, delay, Fn.eval, Fn.swap] <;> rfl)

end Mealy.Machine
