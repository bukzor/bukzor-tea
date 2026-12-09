import Policy.KidsFinance

/-!
# FOREIGN_DECLARED <- BINDINGS STRICTIFY_ONE CONTAINED

"A change to a foreign system breaks only the layers that hold its binding's
types."

In CONTAINED's model a foreign system is a node like a layer: its types have it
as their home. STRICTIFY_ONE and MAY_NAME together say that of the strict
layers and bindings, only the system's one binding declares it. That is the
hypothesis below; it is false of the world side, which may name anything.
-/

namespace Policy.ForeignDeclared

open Policy.Contained

variable {L T : Type} (G : Layering L T)

/-- Of the layers in `G`, only the binding `b` declares the system `s`. -/
def ONLY_ITS_BINDING (s b : L) : Prop := ∀ c, G.declares c s → c = b

theorem foreign_declared (hS : SKIP G) (hP : PASS_OR_WRAP G) (s b : L)
    (h1 : ONLY_ITS_BINDING G s b) (c : L) (h : canBreak G s c) :
    c = b ∨ (G.declares c b ∧ passesOn G b s) := by
  rcases contained G hS hP s c h with hd | ⟨a, hca, has, hp⟩
  · exact .inl (h1 c hd)
  · have := h1 a has
    subst this
    exact .inr ⟨hca, hp⟩

open Policy.KidsFinance in
/-- In kids' finance the root names `toybank` itself, to make a bank, and
declares no binding of it: a change to the system can break the root, which
holds none of the binding's types. -/
theorem foreign_declared_fails_at_the_root :
    canBreak passing .toybank .family ∧ ¬ passing.declares .family .binding ∧
    passing.declares .world .toybank :=
  ⟨⟨by decide, .inl rfl⟩, show ¬ (edge .family .binding = true) by decide, rfl⟩

end Policy.ForeignDeclared
