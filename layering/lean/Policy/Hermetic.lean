import Policy.Graph

/-!
# HERMETIC <- ACYCLIC SKIP ONLY_LAYERS

"A layer is read, built and checked with the layers it reaches and nothing
else, and none of those reaches it back."

The model: things code can mention (`N`), some of them layers; a layer's
declared edges; what each thing's code names; and which layer binds which
foreign system. What a layer needs, to be read, built and checked, is what it
names, and what those name, and so on.
-/

namespace Policy.Hermetic

structure Layering (N : Type) where
  isLayer : N → Prop
  declares : N → N → Prop
  names : N → N → Prop
  /-- `binds b s`: the layer `b` is the binding of the foreign system `s`. -/
  binds : N → N → Prop

variable {N : Type} (G : Layering N)

def reaches : N → N → Prop := Reaches G.declares
def needs : N → N → Prop := Reaches G.names

/-! ## The rules, as hypotheses -/

def ACYCLIC : Prop := ∀ l, ¬ reaches G l l
/-- "Nothing is reached without a declaration": a layer declares what it names. -/
def SKIP : Prop := ∀ a b, G.isLayer a → G.names a b → G.declares a b
/-- "A layer names only layers; a binding names one thing more, the system it binds." -/
def ONLY_LAYERS : Prop := ∀ a b, G.isLayer a → G.names a b → G.isLayer b ∨ G.binds a b
/-- No rule, a fact of the world: somebody else's system names none of our layers. -/
def FOREIGN_NAMES_NO_LAYER : Prop := ∀ a b, ¬ G.isLayer a → G.names a b → ¬ G.isLayer b

/-! ## The benefit -/

/-- HERMETIC, as the benefits page words it. -/
def HERMETIC_AS_WORDED (l : N) : Prop :=
  (∀ x, needs G l x → reaches G l x ∧ G.isLayer x) ∧
  (∀ x, reaches G l x → ¬ reaches G x l)

/-- HERMETIC, as it holds: every layer a layer needs, it reaches; anything else it
needs is a foreign system bound by a binding it reaches (or is), or something
that system needs; and nothing it reaches reaches it back. -/
def HERMETIC (l : N) : Prop :=
  (∀ x, needs G l x → G.isLayer x → reaches G l x) ∧
  (∀ x, needs G l x → ¬ G.isLayer x →
    ∃ b s, (b = l ∨ reaches G l b) ∧ G.binds b s ∧ (s = x ∨ needs G s x)) ∧
  (∀ x, reaches G l x → ¬ reaches G x l)

theorem hermetic (hA : ACYCLIC G) (hS : SKIP G) (hO : ONLY_LAYERS G)
    (hF : FOREIGN_NAMES_NO_LAYER G) : ∀ l, G.isLayer l → HERMETIC G l := by
  intro l hl
  have key : ∀ x, needs G l x → (G.isLayer x ∧ reaches G l x) ∨
      (¬ G.isLayer x ∧ ∃ b s, (b = l ∨ reaches G l b) ∧ G.binds b s ∧ (s = x ∨ needs G s x)) := by
    intro x h
    induction h with
    | @single x hn =>
      rcases Classical.em (G.isLayer x) with hx | hx
      · exact .inl ⟨hx, .single (hS l x hl hn)⟩
      · have hb : G.binds l x := (hO l x hl hn).resolve_left hx
        exact .inr ⟨hx, l, x, .inl rfl, hb, .inl rfl⟩
    | @tail y x _ hn ih =>
      rcases ih with ⟨hy, ry⟩ | ⟨hy, b, s, hb, hbs, hsy⟩
      · rcases Classical.em (G.isLayer x) with hx | hx
        · exact .inl ⟨hx, .tail ry (hS y x hy hn)⟩
        · have hyx : G.binds y x := (hO y x hy hn).resolve_left hx
          exact .inr ⟨hx, y, x, .inr ry, hyx, .inl rfl⟩
      · have hx := hF y x hy hn
        refine .inr ⟨hx, b, s, hb, hbs, .inr ?_⟩
        rcases hsy with e | p
        · subst e; exact .single hn
        · exact .tail p hn
  refine ⟨?_, ?_, ?_⟩
  · intro x h hx
    rcases key x h with ⟨_, r⟩ | ⟨hx', _⟩
    · exact r
    · exact absurd hx hx'
  · intro x h hx
    rcases key x h with ⟨hx', _⟩ | ⟨_, rest⟩
    · exact absurd hx' hx
    · exact rest
  · intro x hlx hxl
    exact hA l (Reaches.trans hlx hxl)

/-- Off the bindings, HERMETIC holds as worded: for a layer that is no binding and
reaches none. -/
theorem hermetic_as_worded_off_the_bindings (hA : ACYCLIC G) (hS : SKIP G) (hO : ONLY_LAYERS G)
    (hF : FOREIGN_NAMES_NO_LAYER G) (l : N) (hl : G.isLayer l)
    (hnb : ∀ b s, (b = l ∨ reaches G l b) → ¬ G.binds b s) : HERMETIC_AS_WORDED G l := by
  obtain ⟨h₁, h₂, h₃⟩ := hermetic G hA hS hO hF l hl
  refine ⟨fun x h => ?_, h₃⟩
  rcases Classical.em (G.isLayer x) with hx | hx
  · exact ⟨h₁ x h hx, hx⟩
  · obtain ⟨b, s, hb, hbs, _⟩ := h₂ x h hx
    exact absurd hbs (hnb b s hb)

/-! ## Counter-models

Each keeps every rule but one, and loses the benefit. The nodes are `Bool` or
`Unit`, so each relation is a small table. -/

/-- HERMETIC as worded fails under every rule: a layer `c` names a binding `b`
(`true`), which names its system `s`; `c` needs `s`, which is no layer.
Nodes: `0` is `c`, `1` is `b`, `2` is `s`. -/
def aboveABinding : Layering (Fin 3) where
  isLayer x := x.val < 2
  declares a b := a.val + 1 = b.val
  names a b := a.val + 1 = b.val
  binds a b := a.val = 1 ∧ b.val = 2

theorem hermetic_as_worded_fails_above_a_binding :
    ACYCLIC aboveABinding ∧ SKIP aboveABinding ∧ ONLY_LAYERS aboveABinding ∧
    FOREIGN_NAMES_NO_LAYER aboveABinding ∧
    aboveABinding.isLayer 0 ∧ ¬ HERMETIC_AS_WORDED aboveABinding 0 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · exact Reaches.irrefl_of_rank (fun x => 3 - x.val)
      (fun x y (h : x.val + 1 = y.val) => by have := y.isLt; omega)
  · intro a b _ h; exact h
  · intro a b ha (h : a.val + 1 = b.val)
    have := b.isLt
    show b.val < 2 ∨ (a.val = 1 ∧ b.val = 2)
    have : a.val < 2 := ha
    omega
  · intro a b ha (h : a.val + 1 = b.val)
    have := b.isLt; have : ¬ a.val < 2 := ha
    show ¬ b.val < 2
    omega
  · show (0 : Nat) < 2; decide
  · intro ⟨h, _⟩
    have hn : needs aboveABinding 0 2 :=
      .tail (b := 1) (.single (show (0 : Nat) + 1 = 1 from rfl)) (show (1 : Nat) + 1 = 2 from rfl)
    exact absurd (h 2 hn).2 (show ¬ (2 : Nat) < 2 by decide)

/-- Without ACYCLIC: one layer that declares itself reaches itself back. -/
def cycle : Layering Unit where
  isLayer _ := True
  declares _ _ := True
  names _ _ := False
  binds _ _ := False

theorem hermetic_needs_acyclic :
    SKIP cycle ∧ ONLY_LAYERS cycle ∧ FOREIGN_NAMES_NO_LAYER cycle ∧ ¬ HERMETIC cycle () := by
  refine ⟨fun _ _ _ h => h.elim, fun _ _ _ h => h.elim, fun _ _ _ h => h.elim, ?_⟩
  intro ⟨_, _, h⟩
  exact h () (.single trivial) (.single trivial)

/-- Without SKIP: layer `true` names layer `false` and declares nothing. -/
def undeclared : Layering Bool where
  isLayer _ := True
  declares _ _ := False
  names a b := a = true ∧ b = false
  binds _ _ := False

theorem hermetic_needs_skip :
    ACYCLIC undeclared ∧ ONLY_LAYERS undeclared ∧ FOREIGN_NAMES_NO_LAYER undeclared ∧
    ¬ HERMETIC undeclared true := by
  refine ⟨fun _ h => ?_, fun _ _ _ _ => .inl trivial, fun _ _ h => absurd trivial h, ?_⟩
  · obtain ⟨_, h⟩ := Reaches.last h; exact h
  · intro ⟨h, _, _⟩
    obtain ⟨_, hd⟩ := Reaches.last (h false (.single ⟨rfl, rfl⟩) trivial)
    exact hd

/-- Without ONLY_LAYERS: layer `true` names and declares `false`, which is no
layer, and binds nothing. -/
def unbound : Layering Bool where
  isLayer b := b = true
  declares a b := a = true ∧ b = false
  names a b := a = true ∧ b = false
  binds _ _ := False

theorem hermetic_needs_only_layers :
    ACYCLIC unbound ∧ SKIP unbound ∧ FOREIGN_NAMES_NO_LAYER unbound ∧ ¬ HERMETIC unbound true := by
  refine ⟨?_, fun _ _ _ h => h, ?_, ?_⟩
  · exact Reaches.irrefl_of_rank (fun b => if b then 1 else 0)
      (fun x y ⟨hx, hy⟩ => by subst hx; subst hy; decide)
  · intro a b ha ⟨hx, _⟩; exact absurd hx ha
  · intro ⟨_, h, _⟩
    obtain ⟨_, _, _, hbs, _⟩ := h false (.single ⟨rfl, rfl⟩) (show ¬ (false = true) by decide)
    exact hbs

end Policy.Hermetic
