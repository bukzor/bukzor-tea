import Policy.Graph

/-!
# TESTED_BELOW's graph half

"A layer's tests run with nothing above the layer present and no effect
performed." The first half, read as "must", is a fact about the graph: nothing
a test layer reaches reaches the tested layer. The second is about effects and
is not modelled.

The model: declared edges, and which layer is which layer's test layer.
-/

namespace Policy.TestedBelow

structure Layering (N : Type) where
  declares : N → N → Prop
  testOf : N → N → Prop

variable {N : Type} (G : Layering N)

def reaches : N → N → Prop := Reaches G.declares

def ACYCLIC : Prop := ∀ l, ¬ reaches G l l

/-- Nothing above the tested layer is present when its tests run. -/
def NOTHING_ABOVE : Prop := ∀ t l x, G.testOf t l → reaches G t x → ¬ reaches G x l

/-- A rule the policy lacks: a test layer declares its layer, and nothing else
that reaches its layer. -/
def TEST_BELOW : Prop := ∀ t l y, G.testOf t l → G.declares t y → y = l ∨ ¬ reaches G y l

theorem nothing_above (hA : ACYCLIC G) (hT : TEST_BELOW G) : NOTHING_ABOVE G := by
  intro t l x htl htx hxl
  obtain ⟨y, hty, hyx⟩ := Reaches.head htx
  rcases hT t l y htl hty with e | hy
  · subst e
    rcases hyx with e | hyx
    · subst e; exact hA _ hxl
    · exact hA _ (Reaches.trans hyx hxl)
  · rcases hyx with e | hyx
    · subst e; exact hy hxl
    · exact hy (Reaches.trans hyx hxl)

/-- Without TEST_BELOW: the tests (2) of `l` (0) declare `u` (1), which
declares `l`. Acyclic, and every edge is declared; `u` is present when `l`'s
tests run. -/
def testsAbove : Layering (Fin 3) where
  declares a b := (a.val = 1 ∧ b.val = 0) ∨ (a.val = 2 ∧ b.val < 2)
  testOf t l := t.val = 2 ∧ l.val = 0

theorem nothing_above_needs_a_rule : ACYCLIC testsAbove ∧ ¬ NOTHING_ABOVE testsAbove := by
  refine ⟨Reaches.irrefl_of_rank (fun x => x.val) (fun x y h => ?_), fun h => ?_⟩
  · rcases h with ⟨hx, hy⟩ | ⟨hx, hy⟩ <;> omega
  · exact h 2 0 1 ⟨rfl, rfl⟩ (.single (.inr ⟨rfl, by decide⟩))
      (.single (.inl ⟨rfl, rfl⟩))

end Policy.TestedBelow
