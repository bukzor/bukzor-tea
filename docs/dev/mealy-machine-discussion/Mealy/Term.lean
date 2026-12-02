import Mealy.Fn

/-! # The kernel: four combinators

`loopD` (the name is from the causal-commutative-arrows literature) is
feedback through a register. There is no bare loop and no bare delay, so a
cycle with no register in it cannot be written. -/

namespace Mealy

inductive Machine : Ty → Ty → Type where
  | arr   {a b : Ty}     (f : Fn a b)                         : Machine a b
  | seq   {a b c : Ty}   (m : Machine a b) (n : Machine b c)  : Machine a c
  | par   {a b c d : Ty} (m : Machine a b) (n : Machine c d)  :
      Machine (.prod a c) (.prod b d)
  | loopD {a b : Ty} (s : Ty) (init : s.denote)
          (body : Machine (.prod a s) (.prod b s))            : Machine a b

infixr:55 " ⟫ " => Machine.seq
infixr:60 " ∥ " => Machine.par

end Mealy
