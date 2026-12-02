import Mealy.Machine

namespace Mealy

namespace Machine

/-! ## Laws on the record

The rewrite laws of `Mealy/Laws.lean`, for records over arbitrary types. The
term-level law of the same name is this one applied to the denotations, since
every term combinator denotes the record one by `rfl`. -/

section Laws
variable {A A' B B' C D S T : Type}

-- category
theorem seq_assoc (M : Machine A B) (N : Machine B C) (P : Machine C D) :
    (M.seq N).seq P ≈ M.seq (N.seq P) :=
  TraceEq.of_map (fun s => (s.1.1, (s.1.2, s.2))) rfl
    (by intro s x; simp [seq] <;> rfl)
theorem id_seq (M : Machine A B) : (arr id).seq M ≈ M :=
  TraceEq.of_map (fun s => s.2) rfl
    (by intro s x; simp [seq, arr] <;> rfl)
theorem seq_id (M : Machine A B) : M.seq (arr id) ≈ M :=
  TraceEq.of_map (fun s => s.1) rfl
    (by intro s x; simp [seq, arr] <;> rfl)

-- pure parts fuse
theorem arr_seq_arr (f : A → B) (g : B → C) : (arr f).seq (arr g) ≈ arr (g ∘ f) :=
  TraceEq.of_map (fun _ => ()) rfl
    (by intro s x; simp [seq, arr])
theorem arr_par_arr (f : A → B) (g : C → D) : (arr f).par (arr g) ≈ arr (Prod.map f g) :=
  TraceEq.of_map (fun _ => ()) rfl
    (by intro s x; simp [par, arr] <;> rfl)
theorem arr_ext {f g : A → B} (h : ∀ x, f x = g x) : arr f ≈ arr g :=
  TraceEq.of_map (fun _ => ()) rfl
    (by intro s x; simp [arr, h])

-- parallel composition, and the symmetric monoidal structure of `par`
theorem exchange (M : Machine A B) (M' : Machine B C) (N : Machine A' B') (N' : Machine B' D) :
    (M.par N).seq (M'.par N') ≈ (M.seq M').par (N.seq N') :=
  TraceEq.of_map (fun s => ((s.1.1, s.2.1), (s.1.2, s.2.2))) rfl
    (by intro s x; simp [seq, par] <;> rfl)
theorem par_unit_left (M : Machine A B) :
    ((arr (id : Unit → Unit)).par M).seq (arr Prod.snd) ≈ (arr Prod.snd).seq M :=
  TraceEq.of_map (fun s => ((), s.1.2)) rfl
    (by intro s x; simp [seq, par, arr] <;> rfl)
theorem par_unit_right (M : Machine A B) :
    (M.par (arr (id : Unit → Unit))).seq (arr Prod.fst) ≈ (arr Prod.fst).seq M :=
  TraceEq.of_map (fun s => ((), s.1.1)) rfl
    (by intro s x; simp [seq, par, arr] <;> rfl)
theorem par_assoc (M : Machine A B) (N : Machine A' B') (P : Machine C D) :
    ((M.par N).par P).seq (arr fun x => (x.1.1, (x.1.2, x.2)))
      ≈ (arr fun x => (x.1.1, (x.1.2, x.2))).seq (M.par (N.par P)) :=
  TraceEq.of_map (fun s => ((), (s.1.1.1, (s.1.1.2, s.1.2)))) rfl
    (by intro s x; simp [seq, par, arr] <;> rfl)
theorem par_swap (M : Machine A B) (N : Machine A' B') :
    (M.par N).seq (arr fun x => (x.2, x.1)) ≈ (arr fun x => (x.2, x.1)).seq (N.par M) :=
  TraceEq.of_map (fun s => ((), (s.1.2, s.1.1))) rfl
    (by intro s x; simp [seq, par, arr] <;> rfl)
theorem swap_swap :
    (arr fun x : A × B => (x.2, x.1)).seq (arr fun x => (x.2, x.1)) ≈ arr id :=
  TraceEq.of_map (fun _ => ()) rfl
    (by intro s x; simp [seq, arr])

-- feedback
theorem loop_tighten_left (H : Machine A' A) (i : S) (F : Machine (A × S) (B × S)) :
    H.seq (loopD S i F) ≈ loopD S i ((H.par (arr id)).seq F) :=
  TraceEq.of_map (fun st => (st.2.1, ((st.1, ()), st.2.2))) rfl
    (by intro st x; simp [seq, par, arr, loopD] <;> rfl)
theorem loop_tighten_right (H : Machine B B') (i : S) (F : Machine (A × S) (B × S)) :
    (loopD S i F).seq H ≈ loopD S i (F.seq (H.par (arr id))) :=
  TraceEq.of_map (fun st => (st.1.1, (st.1.2, (st.2, ())))) rfl
    (by intro st x; simp [seq, par, arr, loopD] <;> rfl)
theorem loop_merge (i : S) (j : T) (F : Machine ((A × S) × T) ((B × S) × T)) :
    loopD S i (loopD T j F)
      ≈ loopD (S × T) (i, j)
          ((arr fun x => ((x.1, x.2.1), x.2.2)).seq
            (F.seq (arr fun x => (x.1.1, (x.1.2, x.2))))) :=
  TraceEq.of_map (fun st => ((st.1, st.2.1), ((), (st.2.2, ())))) rfl
    (by intro st x; simp [seq, arr, loopD] <;> rfl)
/-- State re-encoding: store `e r` in place of `r`. Only `d ∘ e = id` is
    needed, so the new register type may be larger than the old one. -/
theorem loop_reencode (e : S → T) (d : T → S) (hd : ∀ x, d (e x) = x)
    (i : S) (F : Machine (A × S) (B × S)) :
    loopD S i F
      ≈ loopD T (e i) (((arr id).par (arr d)).seq (F.seq ((arr id).par (arr e)))) :=
  TraceEq.of_map (fun st => (e st.1, (((), ()), (st.2, ((), ()))))) rfl
    (by intro st x; simp [seq, par, arr, loopD, hd] <;> rfl)

-- registers: the record forms of `Term.delay` and `Term.mealy`, which the
-- term-level ones denote by `rfl`
def delay (S : Type) (i : S) : Machine S S :=
  loopD S i (arr fun x => (x.2, x.1))

theorem runFrom_delay (i s : S) (xs : List S) :
    (delay S i).runFrom (s, ()) xs = (s :: xs).dropLast := by
  induction xs generalizing s with
  | nil => rfl
  | cons x xs ih =>
    simp only [runFrom, List.dropLast_cons_cons]; exact congrArg _ (ih _)

theorem run_delay (i : S) (xs : List S) : (delay S i).run xs = (i :: xs).dropLast :=
  runFrom_delay i i xs

def mealy (S : Type) (i : S) (f : A × S → B × S) : Machine A B :=
  loopD S i (arr f)

theorem delay_par_delay (i : S) (j : T) :
    (delay S i).par (delay T j) ≈ delay (S × T) (i, j) :=
  TraceEq.of_map (fun st => ((st.1.1, st.2.1), ())) rfl
    (by intro st x; simp [par, delay, arr, loopD] <;> rfl)
theorem retime (f : A → B) (v : A) :
    (delay A v).seq (arr f) ≈ (arr f).seq (delay B (f v)) :=
  TraceEq.of_map (fun st => ((), (f st.1.1, ()))) rfl
    (by intro st x; simp [seq, delay, arr, loopD] <;> rfl)
theorem retime_mealy (i : S) (f : A × S → B × S) (v : A) :
    (delay A v).seq (mealy S i f) ≈ (mealy S (f (v, i)).2 f).seq (delay B (f (v, i)).1) :=
  TraceEq.of_map
    (fun st => (((f (st.1.1, st.2.1)).2, ()), ((f (st.1.1, st.2.1)).1, ()))) rfl
    (by intro st x; simp [seq, delay, mealy, arr, loopD] <;> rfl)

end Laws

end Machine

end Mealy
