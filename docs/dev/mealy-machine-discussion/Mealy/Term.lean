import Mealy.Fn

namespace Mealy

/-! ## 3. The kernel: four combinators

`loopD` is feedback through a register. There is no bare `loop` and no bare
`delay`, so a combinational cycle cannot be written. -/

inductive Term : Ty → Ty → Type where
  | arr   {a b : Ty}     (f : Fn a b)                        : Term a b
  | seq   {a b c : Ty}   (m : Term a b) (n : Term b c) : Term a c
  | par   {a b c d : Ty} (m : Term a b) (n : Term c d)
          : Term (.prod a c) (.prod b d)
  | loopD {a b : Ty} (s : Ty) (init : s.denote)
          (body : Term (.prod a s) (.prod b s))           : Term a b

infixr:55 " ⟫ " => Term.seq
infixr:60 " ∥ " => Term.par

end Mealy
