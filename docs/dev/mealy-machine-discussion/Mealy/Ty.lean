/-! # Type codes: a closed universe of finite types

Types are data, so values can be enumerated, compared, and printed by
recursion on the code. `unit`, `sum`, and `prod` commit to no target: a bit is
`sum unit unit`, and how a `sum` is laid out is a backend's choice. -/

namespace Mealy

inductive Ty where
  | unit
  | sum (a b : Ty)
  | prod (a b : Ty)
  deriving DecidableEq, Repr

namespace Ty

@[reducible] def denote : Ty → Type
  | unit     => Unit
  | sum a b  => a.denote ⊕ b.denote
  | prod a b => a.denote × b.denote

/-- Every value of a type code, in a fixed order. Finiteness, made executable. -/
def elems : (t : Ty) → List t.denote
  | unit     => [()]
  | sum a b  => (elems a).map .inl ++ (elems b).map .inr
  | prod a b => (elems a).flatMap fun x => (elems b).map fun y => (x, y)

/-- Number of values. The target-neutral size of a type. -/
def card : Ty → Nat
  | unit     => 1
  | sum a b  => a.card + b.card
  | prod a b => a.card * b.card

theorem elems_complete : (t : Ty) → (x : t.denote) → x ∈ t.elems
  | unit, () => by simp [elems]
  | sum a _, .inl x => by simp [elems, elems_complete a x]
  | sum _ b, .inr y => by simp [elems, elems_complete b y]
  | prod a b, (x, y) => by simp [elems, elems_complete a x, elems_complete b y]

instance instDecEq : (t : Ty) → DecidableEq t.denote
  | unit     => inferInstanceAs (DecidableEq Unit)
  | sum a b  =>
      let _ := instDecEq a; let _ := instDecEq b
      inferInstanceAs (DecidableEq (a.denote ⊕ b.denote))
  | prod a b =>
      let _ := instDecEq a; let _ := instDecEq b
      inferInstanceAs (DecidableEq (a.denote × b.denote))

/-- The first value in `elems` order. -/
def default : (t : Ty) → t.denote
  | unit     => ()
  | sum a _  => .inl (default a)
  | prod a b => (default a, default b)

instance (t : Ty) : Inhabited t.denote := ⟨default t⟩

/-! ## Bits -/

abbrev bit : Ty := sum unit unit

def ofBool (v : Bool) : bit.denote := if v then .inr () else .inl ()

def toBool : bit.denote → Bool
  | .inl _ => false
  | .inr _ => true

/-- A printable form of a value. Bits print as `0` and `1`. -/
def render : (t : Ty) → t.denote → String
  | unit, _ => "()"
  | sum unit unit, v => if toBool v then "1" else "0"
  | sum a _, .inl x => s!"L{render a x}"
  | sum _ b, .inr y => s!"R{render b y}"
  | prod a b, (x, y) => s!"({render a x},{render b y})"

instance (t : Ty) : Repr t.denote := ⟨fun v _ => t.render v⟩

end Ty
end Mealy
