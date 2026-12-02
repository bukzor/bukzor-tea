import Mealy.MachineLaws

namespace Mealy

namespace Machine

variable {I O : Type}

/-! ## Timing-tolerant equivalence

`≈` compares outputs tick by tick, so a machine and the same machine with a
registered output are not `≈`. `Delayed k M N` is the coarser relation: `N` emits
what `M` emits, `k` ticks later. -/

/-- `N` is `M` delayed by `k` ticks: on every input list, `N`'s outputs from
    tick `k` on are `M`'s outputs from tick 0. What `N` emits in its first `k`
    ticks is unconstrained. -/
def Delayed (k : Nat) (M N : Machine I O) : Prop :=
  ∀ xs, (N.run xs).drop k = (M.run xs).take (xs.length - k)

theorem delayed_zero_iff (M N : Machine I O) : Delayed 0 M N ↔ M ≈ N := by
  have h (xs) : (M.run xs).take (xs.length - 0) = M.run xs :=
    List.take_of_length_le (by simp [run_length])
  exact ⟨fun hd xs => (h xs).symm.trans (hd xs).symm,
         fun he xs => (he xs).symm.trans (h xs).symm⟩

/-! ### Composition of delays -/

theorem Delayed.trans {j k : Nat} {M N P : Machine I O}
    (h₁ : Delayed j M N) (h₂ : Delayed k N P) : Delayed (j + k) M P := by
  intro xs
  rw [Nat.add_comm, ← List.drop_drop, h₂ xs, List.drop_take, h₁ xs, List.take_take]
  congr 1
  omega

theorem Delayed.of_traceEq_left {k : Nat} {M M' N : Machine I O}
    (h : M ≈ M') (hd : Delayed k M' N) : Delayed k M N := by
  intro xs; rw [hd xs, h xs]

theorem Delayed.of_traceEq_right {k : Nat} {M N N' : Machine I O}
    (hd : Delayed k M N) (h : N ≈ N') : Delayed k M N' := by
  intro xs; rw [← h xs, hd xs]

/-! ### The combinators, run on a whole list -/

theorem runFrom_seq {A B C : Type} (M : Machine A B) (N : Machine B C)
    (s : M.State) (t : N.State) (xs : List A) :
    (M.seq N).runFrom (s, t) xs = N.runFrom t (M.runFrom s xs) := by
  induction xs generalizing s t with
  | nil => rfl
  | cons x xs ih => simp only [runFrom]; exact congrArg _ (ih _ _)

theorem run_seq {A B C : Type} (M : Machine A B) (N : Machine B C) (xs : List A) :
    (M.seq N).run xs = N.run (M.run xs) := runFrom_seq M N _ _ xs

theorem run_arr (f : I → O) (xs : List I) : (arr f).run xs = xs.map f := by
  unfold run
  generalize (arr f).init = s
  induction xs with
  | nil => rfl
  | cons x xs ih => simp only [runFrom, List.map]; exact congrArg _ ih

theorem runFrom_par {A B C D : Type} (M : Machine A B) (N : Machine C D)
    (s : M.State) (t : N.State) (xs : List (A × C)) :
    (M.par N).runFrom (s, t) xs
      = (M.runFrom s (xs.map Prod.fst)).zip (N.runFrom t (xs.map Prod.snd)) := by
  induction xs generalizing s t with
  | nil => rfl
  | cons x xs ih =>
    simp only [runFrom, List.map, List.zip_cons_cons]; exact congrArg _ (ih _ _)

theorem run_par {A B C D : Type} (M : Machine A B) (N : Machine C D) (xs : List (A × C)) :
    (M.par N).run xs = (M.run (xs.map Prod.fst)).zip (N.run (xs.map Prod.snd)) :=
  runFrom_par M N _ _ xs

theorem runFrom_delay (i s : O) (xs : List O) :
    (delay O i).runFrom (s, ()) xs = (s :: xs).dropLast := by
  induction xs generalizing s with
  | nil => rfl
  | cons x xs ih =>
    simp only [runFrom, List.dropLast_cons_cons]; exact congrArg _ (ih _)

theorem run_delay (i : O) (xs : List O) : (delay O i).run xs = (i :: xs).dropLast :=
  runFrom_delay i i xs

/-! ### A registered output -/

/-- A machine followed by a one-tick register is that machine delayed by 1, for
    any initial value of the register. -/
theorem Delayed.seq_delay (M : Machine I O) (i : O) : Delayed 1 M (M.seq (delay O i)) := by
  intro xs
  rw [run_seq, run_delay, List.dropLast_eq_take, List.drop_take]
  simp [run_length]

/-! ### Congruence

`Delayed` is a congruence only in part: `seq` with the second machine delayed,
`seq` with the first delayed into a pure machine, and `par` with both sides
delayed alike. -/

private theorem drop_zip {α β : Type} :
    ∀ (k : Nat) (l : List α) (m : List β), (l.zip m).drop k = (l.drop k).zip (m.drop k)
  | 0, _, _ => rfl
  | _ + 1, [], _ => by simp
  | _ + 1, _ :: _, [] => by simp
  | k + 1, _ :: l, _ :: m => by simp [drop_zip k l m]

private theorem take_zip {α β : Type} :
    ∀ (k : Nat) (l : List α) (m : List β), (l.zip m).take k = (l.take k).zip (m.take k)
  | 0, _, _ => by simp
  | _ + 1, [], _ => by simp
  | _ + 1, _ :: _, [] => by simp
  | k + 1, _ :: l, _ :: m => by simp [take_zip k l m]

theorem Delayed.seq_right {A B C : Type} {k : Nat} (M : Machine A B) {N N' : Machine B C}
    (h : Delayed k N N') : Delayed k (M.seq N) (M.seq N') := by
  intro xs
  rw [run_seq, run_seq, h, run_length]

theorem Delayed.seq_left_arr {A B C : Type} {k : Nat} {M M' : Machine A B} (f : B → C)
    (h : Delayed k M M') : Delayed k (M.seq (arr f)) (M'.seq (arr f)) := by
  intro xs
  rw [run_seq, run_seq, run_arr, run_arr, ← List.map_drop, h, List.map_take]

theorem Delayed.par {A B C D : Type} {k : Nat} {M M' : Machine A B} {N N' : Machine C D}
    (hm : Delayed k M M') (hn : Delayed k N N') : Delayed k (M.par N) (M'.par N') := by
  intro xs
  rw [run_par, run_par, drop_zip, hm, hn, take_zip]
  simp

/-- `seq_left_arr` fails for a stateful second machine. The delayed first
    machine feeds it `k` outputs too many, so a machine that flips its input
    on odd ticks sees the real stream out of phase. -/
theorem Delayed.seq_left_counterexample :
    let flipOdd : Machine Bool Bool := mealy Bool false fun x => (x.1 != x.2, !x.2)
    Delayed 1 (arr id) (delay Bool false) ∧
    ¬ Delayed 1 ((arr id).seq flipOdd) ((delay Bool false).seq flipOdd) := by
  refine ⟨(Delayed.seq_delay (arr id) false).of_traceEq_right (id_seq _), ?_⟩
  intro h
  exact absurd (h [false, false]) (by decide)

/-- `Delayed` is not a congruence for `loopD`. Delaying the body delays the
    feedback path too, so the register is read late and holds stale values. -/
theorem Delayed.loopD_counterexample :
    let F : Machine (Bool × Bool) (Bool × Bool) := arr fun x => (x.2, x.1)
    let F' := F.seq (delay (Bool × Bool) (false, true))
    Delayed 1 F F' ∧ ¬ Delayed 1 (loopD Bool false F) (loopD Bool false F') := by
  refine ⟨Delayed.seq_delay _ _, ?_⟩
  intro h
  exact absurd (h [false, false, false]) (by decide)

end Machine

end Mealy
