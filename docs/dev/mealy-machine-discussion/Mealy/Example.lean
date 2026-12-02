import Mealy.Normalize

namespace Mealy

namespace Machine

/-! ### Running example: detect two consecutive ones (docs/background.md)

The state is the previous input. The output is `input AND state`. -/

def twoOnes : Machine .bit .bit :=
  mealy .bit (Ty.ofBool false) <| Fn.ofFun fun v =>
    (Ty.ofBool (Ty.toBool v.1 && Ty.toBool v.2), v.1)

def bits (ns : List Nat) : List Ty.bit.denote := ns.map fun n => Ty.ofBool (n == 1)

#eval " ".intercalate <| (twoOnes.run (bits [0, 1, 1, 0, 1, 1, 1])).map (Ty.render .bit)

example : twoOnes.run (bits [0, 1, 1, 0, 1, 1, 1]) = bits [0, 0, 1, 0, 0, 1, 1] := by
  decide


#eval " ".intercalate <| (twoOnes.normalize.run (bits [0, 1, 1, 0, 1, 1, 1])).map (Ty.render .bit)

example : twoOnes.normalize.run (bits [0, 1, 1, 0, 1, 1, 1]) = twoOnes.run (bits [0, 1, 1, 0, 1, 1, 1]) := by
  decide

end Machine

end Mealy
