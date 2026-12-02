import Mealy.Machine

namespace Mealy

namespace Machine

/-! ## Laws on the record

Rewrite laws of `Mealy/Laws.lean`, for records over arbitrary types. The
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

end Laws

end Machine

end Mealy
