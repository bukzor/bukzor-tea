import Mealy.Equiv

namespace Mealy

namespace Machine

/-! ## 6. Laws  (workflow: state -> test with Plausible -> prove) -/

section Laws
variable {a a' b b' c d s t : Ty}

-- category
theorem seq_assoc (m : Machine a b) (n : Machine b c) (p : Machine c d) :
    (m ⟫ n) ⟫ p ≈ m ⟫ (n ⟫ p) :=
  TraceEq.of_map (fun s => (s.1.1, (s.1.2, s.2))) rfl
    (by intro s x; simp [step] <;> rfl)
theorem id_seq (m : Machine a b) : .arr .id ⟫ m ≈ m :=
  TraceEq.of_map (fun s => s.2) rfl
    (by intro s x; simp [step, Fn.eval] <;> rfl)
theorem seq_id (m : Machine a b) : m ⟫ .arr .id ≈ m :=
  TraceEq.of_map (fun s => s.1) rfl
    (by intro s x; simp [step, Fn.eval] <;> rfl)

-- pure parts fuse
theorem arr_seq_arr (f : Fn a b) (g : Fn b c) :
    (Machine.arr f ⟫ Machine.arr g) ≈ Machine.arr (.comp f g) :=
  TraceEq.of_map (fun _ => ()) rfl
    (by intro s x; simp [step, Fn.eval] <;> rfl)
theorem arr_par_arr (f : Fn a b) (g : Fn c d) :
    (Machine.arr f ∥ Machine.arr g) ≈ Machine.arr (Fn.prodMap f g) :=
  TraceEq.of_map (fun _ => ()) rfl
    (by intro s x; simp [step, Fn.eval, Fn.prodMap] <;> rfl)
theorem arr_ext (f g : Fn a b) (h : f.eval = g.eval) : Machine.arr f ≈ Machine.arr g :=
  TraceEq.of_map (fun _ => ()) rfl
    (by intro s x; simp [step, h] <;> rfl)

-- parallel composition
theorem exchange (m : Machine a b) (m' : Machine b c) (n : Machine a' b') (n' : Machine b' d) :
    (m ∥ n) ⟫ (m' ∥ n') ≈ (m ⟫ m') ∥ (n ⟫ n') :=
  TraceEq.of_map (fun s => ((s.1.1, s.2.1), (s.1.2, s.2.2))) rfl
    (by intro s x; simp [step] <;> rfl)

-- symmetric monoidal structure of `∥`: each structure map commutes with
-- machines in parallel, and swapping twice is the identity
theorem par_unit_left (m : Machine a b) :
    (.arr (.id : Fn .unit .unit) ∥ m) ⟫ .arr .snd ≈ .arr .snd ⟫ m :=
  TraceEq.of_map (fun s => ((), s.1.2)) rfl
    (by intro s x; simp [step, Fn.eval] <;> rfl)
theorem par_unit_right (m : Machine a b) :
    (m ∥ .arr (.id : Fn .unit .unit)) ⟫ .arr .fst ≈ .arr .fst ⟫ m :=
  TraceEq.of_map (fun s => ((), s.1.1)) rfl
    (by intro s x; simp [step, Fn.eval] <;> rfl)
theorem par_assoc (m : Machine a b) (n : Machine a' b') (p : Machine c d) :
    ((m ∥ n) ∥ p) ⟫ .arr Fn.assocR ≈ .arr Fn.assocR ⟫ (m ∥ (n ∥ p)) :=
  TraceEq.of_map (fun s => ((), (s.1.1.1, (s.1.1.2, s.1.2)))) rfl
    (by intro s x; simp [step, Fn.eval, Fn.assocR] <;> rfl)
theorem par_swap (m : Machine a b) (n : Machine a' b') :
    (m ∥ n) ⟫ .arr Fn.swap ≈ .arr Fn.swap ⟫ (n ∥ m) :=
  TraceEq.of_map (fun s => ((), (s.1.2, s.1.1))) rfl
    (by intro s x; simp [step, Fn.eval, Fn.swap] <;> rfl)
theorem swap_swap : .arr (Fn.swap : Fn (.prod a b) (.prod b a)) ⟫ .arr Fn.swap ≈ .arr .id :=
  TraceEq.of_map (fun _ => ()) rfl
    (by intro s x; simp [step, Fn.eval, Fn.swap] <;> rfl)

-- feedback
theorem loop_tighten_left (h : Machine a' a) (i : s.denote) (f : Machine (.prod a s) (.prod b s)) :
    h ⟫ Machine.loopD s i f ≈ Machine.loopD s i ((h ∥ .arr .id) ⟫ f) :=
  TraceEq.of_map (fun st => (st.2.1, ((st.1, ()), st.2.2))) rfl
    (by intro st x; simp [step, Fn.eval] <;> rfl)
theorem loop_tighten_right (h : Machine b b') (i : s.denote) (f : Machine (.prod a s) (.prod b s)) :
    Machine.loopD s i f ⟫ h ≈ Machine.loopD s i (f ⟫ (h ∥ .arr .id)) :=
  TraceEq.of_map (fun st => (st.1.1, (st.1.2, (st.2, ())))) rfl
    (by intro st x; simp [step, Fn.eval] <;> rfl)
theorem loop_merge (i : s.denote) (j : t.denote)
    (f : Machine (.prod (.prod a s) t) (.prod (.prod b s) t)) :
    Machine.loopD s i (Machine.loopD t j f)
      ≈ Machine.loopD (.prod s t) (i, j) (.arr Fn.assocL ⟫ f ⟫ .arr Fn.assocR) :=
  TraceEq.of_map (fun st => ((st.1, st.2.1), ((), (st.2.2, ())))) rfl
    (by intro st x; simp [step, Fn.eval, Fn.assocL, Fn.assocR] <;> rfl)

-- registers
theorem delay_par_delay (i : s.denote) (j : t.denote) :
    (delay s i ∥ delay t j) ≈ delay (.prod s t) (i, j) :=
  TraceEq.of_map (fun st => ((st.1.1, st.2.1), ())) rfl
    (by intro st x; simp [step, delay, Fn.eval, Fn.swap] <;> rfl)

/-- Retiming: a register moves across a pure function if its initial value
    moves with it. Exact: no output is shifted. -/
theorem retime (f : Fn a b) (v : a.denote) :
    delay a v ⟫ Machine.arr f ≈ Machine.arr f ⟫ delay b (f.eval v) :=
  TraceEq.of_map (fun st => ((), (f.eval st.1.1, ()))) rfl
    (by intro st x; simp [step, delay, Fn.eval, Fn.swap] <;> rfl)

/-- Retiming across a stateful machine: the register's first value is consumed
    ahead of time, so the machine starts one step on and the register holds its
    first output. `retime` is the case of a stateless machine. -/
theorem retime_mealy (s : Ty) (i : s.denote) (f : Fn (.prod a s) (.prod b s)) (v : a.denote) :
    delay a v ⟫ mealy s i f ≈ mealy s (f.eval (v, i)).2 f ⟫ delay b (f.eval (v, i)).1 :=
  TraceEq.of_map
    (fun st => (((f.eval (st.1.1, st.2.1)).2, ()), ((f.eval (st.1.1, st.2.1)).1, ()))) rfl
    (by intro st x; simp [step, delay, mealy, Fn.eval, Fn.swap] <;> rfl)

/-- State re-encoding: store `e r` in place of `r`. Only `d ∘ e = id` is
    needed, so the new register type may be larger than the old one. -/
theorem loop_reencode (e : Fn s t) (d : Fn t s) (hd : ∀ x, d.eval (e.eval x) = x)
    (i : s.denote) (f : Machine (.prod a s) (.prod b s)) :
    Machine.loopD s i f
      ≈ Machine.loopD t (e.eval i) ((.arr .id ∥ .arr d) ⟫ f ⟫ (.arr .id ∥ .arr e)) :=
  TraceEq.of_map (fun st => (e.eval st.1, (((), ()), (st.2, ((), ()))))) rfl
    (by intro st x; simp [step, Fn.eval, hd] <;> rfl)

-- TODO: Moore <-> Mealy conversion and `registered` shift outputs by one
--       step, so they need a "delayed equivalence" relation, not `≈`.
end Laws

end Machine

end Mealy
