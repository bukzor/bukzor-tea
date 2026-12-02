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

end Machine

end Mealy
