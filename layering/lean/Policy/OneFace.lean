/-!
# ONE_FACE <- BINDINGS STRICTIFY_ONE

"Every name a facade gives out is that layer's to give, a foreign system's
names included: they are its one binding's."

The model: layers (`L`), foreign systems (`S`), and names (`Nm`). Every name
has one home, a layer or a foreign system. A facade gives names. A layer may
be a binding, and binds systems.
-/

namespace Policy.OneFace

structure Layering (L S Nm : Type) where
  isBinding : L → Prop
  binds : L → S → Prop
  home : Nm → L ⊕ S
  gives : L → Nm → Prop

variable {L S Nm : Type} (G : Layering L S Nm)

/-- The name is the layer's own, or its system's. -/
def toGive (a : L) (n : Nm) : Prop :=
  G.home n = .inl a ∨ ∃ s, G.home n = .inr s ∧ G.binds a s

/-! ## The rules, as hypotheses -/

/-- Outside the bindings, a layer has no names to give but its own. -/
def OWN_TYPES : Prop := ∀ a n, ¬ G.isBinding a → G.gives a n → G.home n = .inl a
/-- A binding gives its own names and its system's. -/
def BINDINGS : Prop := ∀ b n, G.isBinding b → G.gives b n → toGive G b n
/-- STRICTIFY_ONE's first half: a binding binds one thing. -/
def ONE_SYSTEM_PER_BINDING : Prop := ∀ b s s', G.binds b s → G.binds b s' → s = s'
/-- STRICTIFY_ONE's second half: a system has one binding. -/
def ONE_BINDING_PER_SYSTEM : Prop := ∀ b b' s, G.binds b s → G.binds b' s → b = b'
def STRICTIFY_ONE : Prop := ONE_SYSTEM_PER_BINDING G ∧ ONE_BINDING_PER_SYSTEM G

/-! ## The benefit -/

def ONE_FACE : Prop :=
  (∀ a n, G.gives a n → toGive G a n) ∧ (∀ a a' n, G.gives a n → G.gives a' n → a = a')

/-- ONE_FACE needs OWN_TYPES, which its arrow does not name, and only the second
half of STRICTIFY_ONE. -/
theorem one_face (hO : OWN_TYPES G) (hB : BINDINGS G) (h1 : ONE_BINDING_PER_SYSTEM G) :
    ONE_FACE G := by
  have give : ∀ a n, G.gives a n → toGive G a n := by
    intro a n h
    rcases Classical.em (G.isBinding a) with hb | hb
    · exact hB a n hb h
    · exact .inl (hO a n hb h)
  refine ⟨give, fun a a' n h h' => ?_⟩
  rcases give a n h with e | ⟨s, e, hs⟩ <;> rcases give a' n h' with e' | ⟨s', e', hs'⟩
  · exact Sum.inl.inj (e.symm.trans e')
  · exact nomatch e.symm.trans e'
  · exact nomatch e.symm.trans e'
  · have : s = s' := Sum.inr.inj (e.symm.trans e')
    subst this
    exact h1 a a' s hs hs'

theorem one_face_of_strictify_one (hO : OWN_TYPES G) (hB : BINDINGS G) (h1 : STRICTIFY_ONE G) :
    ONE_FACE G :=
  one_face G hO hB h1.2

/-! ## Counter-models: two layers (`Bool`) give one name -/

/-- Without OWN_TYPES: a strict layer re-exports another's name. -/
def reexport : Layering Bool Unit Unit where
  isBinding _ := False
  binds _ _ := False
  home _ := .inl false
  gives _ _ := True

theorem one_face_needs_own_types :
    BINDINGS reexport ∧ STRICTIFY_ONE reexport ∧ ¬ ONE_FACE reexport :=
  ⟨fun _ _ h => h.elim, ⟨fun _ _ _ h => h.elim, fun _ _ _ h => h.elim⟩,
    fun ⟨_, h⟩ => Bool.noConfusion (h true false () trivial trivial)⟩

/-- Without BINDINGS: each layer binds a system of its own (`binds b s` when
`b = s`), and the binding `true` gives the other system's name too. -/
def strays : Layering Bool Bool Unit where
  isBinding _ := True
  binds b s := b = s
  home _ := .inr false
  gives _ _ := True

theorem one_face_needs_bindings :
    OWN_TYPES strays ∧ STRICTIFY_ONE strays ∧ ¬ ONE_FACE strays :=
  ⟨fun _ _ h => absurd trivial h,
    ⟨fun _ _ _ h h' => h.symm.trans h', fun _ _ _ h h' => h.trans h'.symm⟩,
    fun ⟨_, h⟩ => Bool.noConfusion (h true false () trivial trivial)⟩

/-- Without STRICTIFY_ONE: two bindings of one system each give its name. -/
def twoBindings : Layering Bool Unit Unit where
  isBinding _ := True
  binds _ _ := True
  home _ := .inr ()
  gives _ _ := True

theorem one_face_needs_one_binding_per_system :
    OWN_TYPES twoBindings ∧ BINDINGS twoBindings ∧ ONE_SYSTEM_PER_BINDING twoBindings ∧
    ¬ ONE_FACE twoBindings :=
  ⟨fun _ _ h => absurd trivial h, fun _ _ _ _ => .inr ⟨(), rfl, trivial⟩,
    fun _ _ _ _ _ => rfl,
    fun ⟨_, h⟩ => Bool.noConfusion (h true false () trivial trivial)⟩

end Policy.OneFace
