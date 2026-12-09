/-!
# Reaching: a relation taken transitively

`Reaches r a b`: `b` is got from `a` by one or more `r`-steps. "Reaches" in the
benefits page is `Reaches declares`; what a layer needs is `Reaches names`.
-/

namespace Policy

inductive Reaches {α : Type} (r : α → α → Prop) (a : α) : α → Prop
  | single {b : α} : r a b → Reaches r a b
  | tail {b c : α} : Reaches r a b → r b c → Reaches r a c

namespace Reaches

variable {α : Type} {r s : α → α → Prop}

theorem trans {a b c : α} (h₁ : Reaches r a b) (h₂ : Reaches r b c) : Reaches r a c := by
  induction h₂ with
  | single h => exact .tail h₁ h
  | tail _ h ih => exact .tail ih h

theorem mono (hrs : ∀ x y, r x y → s x y) {a b : α} (h : Reaches r a b) : Reaches s a b := by
  induction h with
  | single h => exact .single (hrs _ _ h)
  | tail _ h ih => exact .tail ih (hrs _ _ h)

/-- The first step of a path. -/
theorem head {a b : α} (h : Reaches r a b) : ∃ c, r a c ∧ (c = b ∨ Reaches r c b) := by
  induction h with
  | single h => exact ⟨_, h, .inl rfl⟩
  | tail _ h ih =>
    obtain ⟨c, hac, hcb⟩ := ih
    refine ⟨c, hac, .inr ?_⟩
    cases hcb with
    | inl e => subst e; exact .single h
    | inr p => exact .tail p h

/-- The last step of a path. -/
theorem last {a b : α} (h : Reaches r a b) : ∃ c, r c b := by
  cases h with
  | single h => exact ⟨_, h⟩
  | tail _ h => exact ⟨_, h⟩

/-- A relation that lowers a rank never reaches back: the tool for showing a
counter-model acyclic. -/
theorem rank_lt (rank : α → Nat) (hr : ∀ x y, r x y → rank y < rank x) {a b : α}
    (h : Reaches r a b) : rank b < rank a := by
  induction h with
  | single h => exact hr _ _ h
  | tail _ h ih => exact Nat.lt_trans (hr _ _ h) ih

theorem irrefl_of_rank (rank : α → Nat) (hr : ∀ x y, r x y → rank y < rank x) (a : α) :
    ¬ Reaches r a a :=
  fun h => Nat.lt_irrefl _ (rank_lt rank hr h)

end Reaches

end Policy
