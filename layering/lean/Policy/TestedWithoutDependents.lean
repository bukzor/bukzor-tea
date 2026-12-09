import Policy.Graph

/-!
# TESTED_WITHOUT_DEPENDENTS <- ACYCLIC TESTS_NAME_NO_DEPENDENT

"A layer's tests run without its dependents present, and no effect
performed." The first half is a fact about the graph: of what a test layer
reaches, none is a dependent of the layer it tests. The second half is about
effects and is not modelled.

A layer's dependents are the layers that reach it. What is present when a
layer's tests run is the test layer and what it reaches.

The model: declared edges, and which layer is which layer's test layer.
-/

namespace Policy.TestedWithoutDependents

structure Layering (N : Type) where
  declares : N → N → Prop
  testOf : N → N → Prop

variable {N : Type} (G : Layering N)

def reaches : N → N → Prop := Reaches G.declares

def ACYCLIC : Prop := ∀ l, ¬ reaches G l l

/-- `d` is a dependent of `l`. -/
def dependent (d l : N) : Prop := reaches G d l

/-- No dependent of the tested layer is present when its tests run. -/
def TESTED_WITHOUT_DEPENDENTS : Prop :=
  ∀ t l x, G.testOf t l → reaches G t x → ¬ dependent G x l

/-- The rule: a test layer declares its layer, and nothing else that reaches
its layer. -/
def TESTS_NAME_NO_DEPENDENT : Prop :=
  ∀ t l y, G.testOf t l → G.declares t y → y = l ∨ ¬ reaches G y l

theorem tested_without_dependents (hA : ACYCLIC G) (hT : TESTS_NAME_NO_DEPENDENT G) :
    TESTED_WITHOUT_DEPENDENTS G := by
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

/-- Without TESTS_NAME_NO_DEPENDENT: the tests (2) of `l` (0) declare `u` (1),
which declares `l`. Acyclic, and every edge is declared; `u` is a dependent of
`l`, present when `l`'s tests run. -/
def testsAbove : Layering (Fin 3) where
  declares a b := (a.val = 1 ∧ b.val = 0) ∨ (a.val = 2 ∧ b.val < 2)
  testOf t l := t.val = 2 ∧ l.val = 0

theorem tested_without_dependents_needs_the_rule :
    ACYCLIC testsAbove ∧ ¬ TESTED_WITHOUT_DEPENDENTS testsAbove := by
  refine ⟨Reaches.irrefl_of_rank (fun x => x.val) (fun x y h => ?_), fun h => ?_⟩
  · rcases h with ⟨hx, hy⟩ | ⟨hx, hy⟩ <;> omega
  · exact h 2 0 1 ⟨rfl, rfl⟩ (.single (.inr ⟨rfl, by decide⟩))
      (.single (.inl ⟨rfl, rfl⟩))

/-- Without ACYCLIC: the tests (1) of `l` (0) declare only `l`, which declares
them back. The rule holds, and the tests are a dependent of `l`, reached from
themselves. -/
def cycle : Layering (Fin 2) where
  declares a b := (a.val = 1 ∧ b.val = 0) ∨ (a.val = 0 ∧ b.val = 1)
  testOf t l := t.val = 1 ∧ l.val = 0

theorem tested_without_dependents_needs_acyclic :
    TESTS_NAME_NO_DEPENDENT cycle ∧ ¬ TESTED_WITHOUT_DEPENDENTS cycle := by
  have to_l : reaches cycle 1 0 := .single (.inl ⟨rfl, rfl⟩)
  have to_t : reaches cycle 1 1 := .tail to_l (.inr ⟨rfl, rfl⟩)
  refine ⟨fun t l y htl hty => .inl ?_, fun h => h 1 0 1 ⟨rfl, rfl⟩ to_t to_l⟩
  rcases hty with ⟨hx, hy⟩ | ⟨hx, hy⟩ <;> rcases htl with ⟨ht, hl⟩ <;> omega

end Policy.TestedWithoutDependents
