namespace Mealy

/-! ## 1. Closed universe of finite types

`unit`, `sum`, and `prod` commit to no target. A bit is `sum unit unit`, and
how a `sum` is laid out in memory or in wires is a backend's choice. -/

inductive Ty where
  | unit
  | sum  (a b : Ty)
  | prod (a b : Ty)
  deriving DecidableEq, Repr

@[reducible] def Ty.denote : Ty → Type
  | .unit     => Unit
  | .sum a b  => a.denote ⊕ b.denote
  | .prod a b => a.denote × b.denote

/-- Every value of a type code, in a fixed order. Finiteness, made executable. -/
def Ty.elems : (t : Ty) → List t.denote
  | .unit     => [()]
  | .sum a b  => (Ty.elems a).map .inl ++ (Ty.elems b).map .inr
  | .prod a b => (Ty.elems a).flatMap fun x => (Ty.elems b).map fun y => (x, y)

/-- Number of values. The target-neutral size of a type. -/
def Ty.card : Ty → Nat
  | .unit     => 1
  | .sum a b  => a.card + b.card
  | .prod a b => a.card * b.card

abbrev Ty.bit : Ty := .sum .unit .unit
def Ty.ofBool (v : Bool) : Ty.bit.denote := if v then .inr () else .inl ()
def Ty.toBool : Ty.bit.denote → Bool
  | .inl _ => false
  | .inr _ => true

instance Ty.instDecEq : (t : Ty) → DecidableEq t.denote
  | .unit     => inferInstanceAs (DecidableEq Unit)
  | .sum a b  => let _ := instDecEq a; let _ := instDecEq b
                 inferInstanceAs (DecidableEq (a.denote ⊕ b.denote))
  | .prod a b => let _ := instDecEq a; let _ := instDecEq b
                 inferInstanceAs (DecidableEq (a.denote × b.denote))

/-- A printable form of a value. Bits print as `0` and `1`. -/
def Ty.render : (t : Ty) → t.denote → String
  | .unit,          _ => "()"
  | .sum .unit .unit, v => if Ty.toBool v then "1" else "0"
  | .sum a _,  .inl x => s!"L{render a x}"
  | .sum _ b,  .inr y => s!"R{render b y}"
  | .prod a b,      v => s!"({render a v.1},{render b v.2})"

/-- The first value in `elems` order. -/
def Ty.default : (t : Ty) → t.denote
  | .unit     => ()
  | .sum a _  => .inl a.default
  | .prod a b => (a.default, b.default)
instance (t : Ty) : Inhabited t.denote := ⟨t.default⟩

theorem Ty.elems_complete : (t : Ty) → (x : t.denote) → x ∈ t.elems
  | .unit, () => by simp [elems]
  | .sum a _, .inl x => by simp [elems, elems_complete a x]
  | .sum _ b, .inr y => by simp [elems, elems_complete b y]
  | .prod a b, (x, y) => by simp [elems, elems_complete a x, elems_complete b y]

/-- `elems` lists exactly `card` values. -/
theorem _root_.Mealy.Ty.elems_length : (t : Ty) → t.elems.length = t.card
  | .unit => rfl
  | .sum a b => by simp [Ty.elems, Ty.card, Ty.elems_length a, Ty.elems_length b]
  | .prod a b => by
      simp [Ty.elems, Ty.card, List.length_flatMap, List.map_const',
        Ty.elems_length a, Ty.elems_length b]

-- TODO: add `vec (n : Nat) (a : Ty)` once the basics work; it is sugar for nested `prod`.

end Mealy
