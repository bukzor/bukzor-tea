/-!
# CONTAINED <- SKIP PASS_OR_WRAP

"A change to what a layer gives out can break only the layers that hold its
types: those that declare it, and those handed its types by a layer that
passes them on. It stops at any layer that gives an opaque type of its own."

The model: layers (`L`) and types (`T`). Every type has one home, the layer
that made it (OWN_TYPES's "one name and one home"). A layer's facade mentions
types (`gives`). A layer holds a type if the type is its own, or a facade of a
layer it names mentions it: that is every way a value reaches a layer's code,
from what it calls and from what calls it (whose signature is its own facade).
A change to what `m` gives out can break `c` if `c` names `m`, or holds a type
of `m`.
-/

namespace Policy.Contained

structure Layering (L T : Type) where
  declares : L → L → Prop
  /-- The layer's code mentions a definition of the other: calls it, names its type. -/
  names : L → L → Prop
  home : T → L
  /-- The layer's facade mentions the type, written out or inferred. -/
  gives : L → T → Prop

variable {L T : Type} (G : Layering L T)

def holds (c : L) (t : T) : Prop := G.home t = c ∨ ∃ a, G.names c a ∧ G.gives a t

/-- A change to what `m` gives out can break `c`. -/
def canBreak (m c : L) : Prop := c ≠ m ∧ (G.names c m ∨ ∃ t, G.home t = m ∧ holds G c t)

/-- `a` passes a type of `m` on. -/
def passesOn (a m : L) : Prop := a ≠ m ∧ ∃ t, G.home t = m ∧ G.gives a t

/-! ## The rules, as hypotheses -/

def SKIP : Prop := ∀ a b, G.names a b → G.declares a b
/-- A facade gives a type of its own, or passes on one of a layer it declares. -/
def PASS_OR_WRAP : Prop := ∀ a t, G.gives a t → G.home t = a ∨ G.declares a (G.home t)
/-- No rule: every type a facade mentions is written in it, so its home is named.
True of a host that has every signature written out (Rust's functions); false
of one that infers a return type (Python, TypeScript). -/
def WRITTEN : Prop := ∀ a t, G.gives a t → G.home t = a ∨ G.names a (G.home t)

/-! ## The benefit -/

def CONTAINED : Prop :=
  ∀ m c, canBreak G m c →
    G.declares c m ∨ ∃ a, G.declares c a ∧ G.declares a m ∧ passesOn G a m

theorem contained (hS : SKIP G) (hP : PASS_OR_WRAP G) : CONTAINED G := by
  intro m c ⟨hcm, h⟩
  rcases h with hn | ⟨t, ht, hh⟩
  · exact .inl (hS c m hn)
  · rcases hh with hc | ⟨a, hna, hat⟩
    · exact absurd (hc.symm.trans ht) hcm
    · rcases Classical.em (a = m) with e | ham
      · subst e; exact .inl (hS c a hna)
      · rcases hP a t hat with ha | hd
        · exact absurd (ha.symm.trans ht) ham
        · rw [ht] at hd
          exact .inr ⟨a, hS c a hna, hd, ham, t, ht, hat⟩

/-- The stop: when no layer between passes `m`'s types on, only `m`'s own
declarers can break. -/
theorem contained_stop (hS : SKIP G) (hP : PASS_OR_WRAP G) (m c : L)
    (hwrap : ∀ a, G.declares c a → G.declares a m → ¬ passesOn G a m)
    (h : canBreak G m c) : G.declares c m := by
  rcases contained G hS hP m c h with hd | ⟨a, hca, ham, hp⟩
  · exact hd
  · exact absurd hp (hwrap a hca ham)

/-- Where every facade's types are written out, SKIP gives PASS_OR_WRAP. -/
theorem pass_or_wrap_of_skip (hS : SKIP G) (hW : WRITTEN G) : PASS_OR_WRAP G := by
  intro a t h
  rcases hW a t h with e | hn
  · exact .inl e
  · exact .inr (hS a _ hn)

/-! ## Models

Layers are `Fin n`; the one type of `m` is the only type that matters. -/

/-- The page's own example: `c` (0) declares `a` (1), `a` declares `m` (2); a
function of `a` returns `m`'s type. Every rule holds, and a change to `m` can
break `c`, which never declared `m`: the second clause is needed. -/
def handedOn : Layering (Fin 3) Unit where
  declares x y := x.val + 1 = y.val
  names x y := x.val + 1 = y.val
  home _ := 2
  gives x _ := x.val ≥ 1

theorem handed_on_breaks_an_undeclaring_layer :
    SKIP handedOn ∧ PASS_OR_WRAP handedOn ∧ canBreak handedOn 2 0 ∧ ¬ handedOn.declares 0 2 := by
  refine ⟨fun _ _ h => h, ?_, ?_, ?_⟩
  · intro x _ (h : x.val ≥ 1)
    have := x.isLt
    rcases Nat.lt_or_ge x.val 2 with h' | h'
    · exact .inr (by show x.val + 1 = 2; omega)
    · exact .inl (Fin.ext (by show 2 = x.val; omega))
  · exact ⟨by decide, .inr ⟨(), rfl, .inr ⟨1, rfl, show (1 : Nat) ≥ 1 by decide⟩⟩⟩
  · show ¬ (0 + 1 = 2); decide

/-- The same, with `a` wrapping: its facade gives a type of its own. The change
stops at `a`. The type `true` is `m`'s, and `false` is `a`'s opaque one. -/
def wrapped : Layering (Fin 3) Bool where
  declares x y := x.val + 1 = y.val
  names x y := x.val + 1 = y.val
  home t := if t then 2 else 1
  gives x t := (x.val = 1 ∧ t = false) ∨ (x.val = 2 ∧ t = true)

theorem wrapping_stops_the_change :
    SKIP wrapped ∧ PASS_OR_WRAP wrapped ∧ ¬ canBreak wrapped 2 0 := by
  refine ⟨fun _ _ h => h, ?_, ?_⟩
  · intro x t h
    rcases h with ⟨hx, ht⟩ | ⟨hx, ht⟩ <;> subst ht <;> exact .inl (Fin.ext (by rw [hx]; rfl))
  · intro ⟨_, h⟩
    rcases h with hn | ⟨t, ht, hh⟩
    · exact absurd hn (show ¬ (0 + 1 = 2) by decide)
    · rcases hh with hc | ⟨a, hna, hat⟩
      · exact absurd (hc.symm.trans ht) (by decide)
      · have ha : a.val = 1 := by have : 0 + 1 = a.val := hna; omega
        rcases hat with ⟨_, e⟩ | ⟨h2, _⟩
        · subst e; exact absurd ht (by decide)
        · omega

/-- Without SKIP: `c` (0) calls `a` (1) without declaring it, and holds the
type of `m` (2) that `a` passes on. -/
def callsUndeclared : Layering (Fin 3) Unit where
  declares x y := x.val = 1 ∧ y.val = 2
  names x y := x.val + 1 = y.val
  home _ := 2
  gives x _ := x.val ≥ 1

theorem contained_needs_skip :
    PASS_OR_WRAP callsUndeclared ∧ ¬ CONTAINED callsUndeclared := by
  refine ⟨?_, ?_⟩
  · intro x _ (h : x.val ≥ 1)
    have := x.isLt
    rcases Nat.lt_or_ge x.val 2 with h' | h'
    · exact .inr ⟨by omega, rfl⟩
    · exact .inl (Fin.ext (by show 2 = x.val; omega))
  · intro hC
    have hb : canBreak callsUndeclared 2 0 :=
      ⟨by decide, .inr ⟨(), rfl, .inr ⟨1, rfl, show (1 : Nat) ≥ 1 by decide⟩⟩⟩
    rcases hC 2 0 hb with ⟨h, _⟩ | ⟨_, ⟨h, _⟩, _⟩ <;> exact absurd h (by decide)

/-- Without PASS_OR_WRAP: `c` (0) declares `a` (1), `a` declares `b` (2), `b`
declares `m` (3). `b` passes `m`'s type on, and so does `a`, inferring it
from `b` without naming `m` (Python's `def f(): return b.g()`). `c` holds
`m`'s type, three edges away. -/
def inferred : Layering (Fin 4) Unit where
  declares x y := x.val + 1 = y.val
  names x y := x.val + 1 = y.val
  home _ := 3
  gives x _ := x.val ≥ 1

theorem contained_needs_pass_or_wrap :
    SKIP inferred ∧ ¬ CONTAINED inferred := by
  refine ⟨fun _ _ h => h, ?_⟩
  intro hC
  have hb : canBreak inferred 3 0 :=
    ⟨by decide, .inr ⟨(), rfl, .inr ⟨1, rfl, show (1 : Nat) ≥ 1 by decide⟩⟩⟩
  rcases hC 3 0 hb with h | ⟨a, h₁, h₂, _⟩
  · exact absurd h (show ¬ (0 + 1 = 3) by decide)
  · have : 0 + 1 = a.val := h₁
    have : a.val + 1 = 3 := h₂
    omega

end Policy.Contained
