/-!
# WIRING_DECLARED <- SKIP TEST_LAYER EDGE_USED

"The listing is the naming relation: a layer declares another exactly when its
own code names it."

The model: layers (`L`) and pieces of code (`P`). Each piece is covered by one
layer's declaration (its `owner`), mentions layers, and is a test or not. A
layer may be another's test layer (`testOf t l`). A layer's own code is the
pieces it owns that are of its kind: tests for a test layer, the rest for any
other.
-/

namespace Policy.WiringDeclared

structure Layering (L P : Type) where
  declares : L → L → Prop
  owner : P → L
  mentions : P → L → Prop
  isTest : P → Prop
  testOf : L → L → Prop

variable {L P : Type} (G : Layering L P)

def isTestLayer (l : L) : Prop := ∃ u, G.testOf l u
/-- What the code a layer's declaration covers names. -/
def names (l m : L) : Prop := ∃ p, G.owner p = l ∧ G.mentions p m
/-- What a layer's own code names. -/
def namesOwn (l m : L) : Prop :=
  ∃ p, G.owner p = l ∧ (G.isTest p ↔ isTestLayer G l) ∧ G.mentions p m
/-- What a layer may name when a test layer sees what its layer sees
(TEST_INHERITS, the hosts' mechanism for test dependencies). -/
def sees (l m : L) : Prop := G.declares l m ∨ ∃ u, G.testOf l u ∧ (m = u ∨ G.declares u m)

/-! ## The rules, as hypotheses -/

def SKIP : Prop := ∀ l m, names G l m → G.declares l m
/-- SKIP as a host checks it under TEST_INHERITS. -/
def SKIP_INHERITING : Prop := ∀ l m, names G l m → sees G l m
/-- A test belongs to a test layer, and a test layer holds only tests. -/
def TEST_LAYER : Prop := ∀ p, G.isTest p ↔ isTestLayer G (G.owner p)
def EDGE_USED : Prop := ∀ l m, G.declares l m → names G l m

/-! ## The benefit -/

def WIRING_DECLARED_AS_WORDED : Prop := ∀ l m, G.declares l m ↔ namesOwn G l m

theorem names_own_of_test_layer (hT : TEST_LAYER G) (l m : L) :
    names G l m ↔ namesOwn G l m := by
  constructor
  · intro ⟨p, ho, hm⟩
    exact ⟨p, ho, by rw [← ho]; exact hT p, hm⟩
  · intro ⟨p, ho, _, hm⟩
    exact ⟨p, ho, hm⟩

theorem wiring_declared_as_worded (hS : SKIP G) (hT : TEST_LAYER G) (hE : EDGE_USED G) :
    WIRING_DECLARED_AS_WORDED G := by
  intro l m
  rw [← names_own_of_test_layer G hT]
  exact ⟨hE l m, hS l m⟩

/-- WIRING_DECLARED as it holds under TEST_INHERITS: exact for every layer but a test
layer; a test layer's own declaration is only what its tests name beyond what
its layer gives them to see. -/
theorem wiring_declared (hS : SKIP_INHERITING G) (hT : TEST_LAYER G) (hE : EDGE_USED G) :
    (∀ l m, ¬ isTestLayer G l → (G.declares l m ↔ namesOwn G l m)) ∧
    (∀ t m, G.declares t m → namesOwn G t m) ∧
    (∀ t m, namesOwn G t m → sees G t m) := by
  refine ⟨fun l m hl => ?_, fun t m h => ?_, fun t m h => ?_⟩
  · rw [← names_own_of_test_layer G hT]
    refine ⟨hE l m, fun h => ?_⟩
    rcases hS l m h with hd | ⟨u, hu, _⟩
    · exact hd
    · exact absurd ⟨u, hu⟩ hl
  · exact (names_own_of_test_layer G hT t m).mp (hE t m h)
  · exact hS t m ((names_own_of_test_layer G hT t m).mpr h)

/-! ## Counter-models -/

/-- Without SKIP: a piece names a layer its owner does not declare. -/
def undeclared : Layering Bool Unit where
  declares _ _ := False
  owner _ := true
  mentions _ m := m = false
  isTest _ := False
  testOf _ _ := False

theorem wiring_declared_needs_skip :
    TEST_LAYER undeclared ∧ EDGE_USED undeclared ∧ ¬ WIRING_DECLARED_AS_WORDED undeclared := by
  refine ⟨fun _ => ⟨False.elim, fun ⟨_, h⟩ => h.elim⟩, fun _ _ h => h.elim, fun h => ?_⟩
  exact (h true false).mpr ⟨(), rfl, ⟨False.elim, fun ⟨_, h⟩ => h.elim⟩, rfl⟩

/-- Without TEST_LAYER, the Python's first cut: `host` (`true`) declares
`record` (`false`), and only host's tests, which host's declaration covers,
name it. -/
def hostRecord : Layering Bool Unit where
  declares l m := l = true ∧ m = false
  owner _ := true
  mentions _ m := m = false
  isTest _ := True
  testOf _ _ := False

theorem wiring_declared_needs_test_layer :
    SKIP hostRecord ∧ EDGE_USED hostRecord ∧ ¬ WIRING_DECLARED_AS_WORDED hostRecord := by
  refine ⟨fun l m ⟨_, ho, hm⟩ => ⟨ho.symm, hm⟩, fun l m ⟨hl, hm⟩ => ⟨(), hl.symm, hm⟩, ?_⟩
  intro h
  obtain ⟨_, _, hiff, _⟩ := (h true false).mp ⟨rfl, rfl⟩
  obtain ⟨_, hu⟩ := hiff.mp trivial
  exact hu

/-- Without EDGE_USED: a declared edge that no code uses. -/
def unused : Layering Bool Unit where
  declares l m := l = true ∧ m = false
  owner _ := true
  mentions _ _ := False
  isTest _ := False
  testOf _ _ := False

theorem wiring_declared_needs_edge_used :
    SKIP unused ∧ TEST_LAYER unused ∧ ¬ WIRING_DECLARED_AS_WORDED unused := by
  refine ⟨fun _ _ ⟨_, _, h⟩ => h.elim, fun _ => ⟨False.elim, fun ⟨_, h⟩ => h.elim⟩, fun h => ?_⟩
  obtain ⟨_, _, _, hm⟩ := (h true false).mp ⟨rfl, rfl⟩
  exact hm

/-- Under TEST_INHERITS, WIRING_DECLARED as worded fails: the child (0) declares money
(1); the child's tests (2) name both and declare neither, since they see what
the child sees. Every rule holds. Pieces: `false` is the child's code, `true`
its tests. -/
def inherited : Layering (Fin 3) Bool where
  declares l m := l.val = 0 ∧ m.val = 1
  owner p := if p then 2 else 0
  mentions p m := if p then m.val < 2 else m.val = 1
  isTest p := p = true
  testOf t l := t.val = 2 ∧ l.val = 0

theorem wiring_declared_as_worded_fails_under_test_inherits :
    SKIP_INHERITING inherited ∧ TEST_LAYER inherited ∧ EDGE_USED inherited ∧
    ¬ WIRING_DECLARED_AS_WORDED inherited := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro l m ⟨p, ho, hm⟩
    cases p with
    | false =>
      subst ho
      exact .inl ⟨rfl, hm⟩
    | true =>
      subst ho
      have hm : m.val < 2 := hm
      refine .inr ⟨0, ⟨rfl, rfl⟩, ?_⟩
      rcases Nat.lt_or_ge m.val 1 with h | h
      · exact .inl (Fin.ext (by show m.val = 0; omega))
      · exact .inr ⟨rfl, by show m.val = 1; omega⟩
  · intro p
    cases p with
    | false =>
      exact ⟨fun h => absurd h (show ¬ (false = true) by decide),
        fun ⟨_, h, _⟩ => absurd h (show ¬ ((0 : Fin 3).val = 2) by decide)⟩
    | true => exact ⟨fun _ => ⟨0, rfl, rfl⟩, fun _ => rfl⟩
  · intro l m ⟨hl, hm⟩
    refine ⟨false, Fin.ext (by show 0 = l.val; omega), hm⟩
  · intro h
    obtain ⟨h₂, _⟩ := (h 2 1).mpr ⟨true, rfl, ⟨fun _ => ⟨0, rfl, rfl⟩, fun _ => rfl⟩,
      show (1 : Nat) < 2 by decide⟩
    exact absurd h₂ (by decide)

end Policy.WiringDeclared
