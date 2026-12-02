import Mealy.Opt
import Mealy.Export

namespace Mealy

namespace Term

/-! ### Running example: detect two consecutive ones (docs/background.md)

The state is the previous input. The output is `input AND state`. -/

def twoOnes : Term .bit .bit :=
  mealy .bit (Ty.ofBool false) <| Fn.ofFun fun v =>
    (Ty.ofBool (Ty.toBool v.1 && Ty.toBool v.2), v.1)

def bits (ns : List Nat) : List Ty.bit.denote := ns.map fun n => Ty.ofBool (n == 1)

#eval " ".intercalate <| (twoOnes.run (bits [0, 1, 1, 0, 1, 1, 1])).map (Ty.render .bit)

example : twoOnes.run (bits [0, 1, 1, 0, 1, 1, 1]) = bits [0, 0, 1, 0, 0, 1, 1] := by
  decide


#eval twoOnes.traceJson (bits [0, 1, 1, 0, 1, 1, 1])

#eval " ".intercalate <| (twoOnes.normalize.run (bits [0, 1, 1, 0, 1, 1, 1])).map (Ty.render .bit)

example : twoOnes.normalize.run (bits [0, 1, 1, 0, 1, 1, 1]) = twoOnes.run (bits [0, 1, 1, 0, 1, 1, 1]) := by
  decide

/-! ### A dead register

`twoOnes` beside an eight-state tick counter whose value never reaches the
output. `dropDeadReg` removes the counter's register; the logic that advances
it stays in the body. -/

/-- Eight states, as an eightfold `sum` of `unit`. -/
abbrev eight : Ty :=
  .sum .unit (.sum .unit (.sum .unit (.sum .unit (.sum .unit (.sum .unit (.sum .unit .unit))))))

/-- Advance to the next state of `eight`, wrapping around. -/
def tick : Fn eight eight := Fn.ofFun fun x =>
  eight.elems.getD ((eight.elems.idxOf x + 1) % eight.card) x

def twoOnesCounted : Term .bit .bit :=
  .loopD eight (.inl ()) (twoOnes ∥ .arr tick)

#eval twoOnesCounted.cost CostModel.size
#eval (dropDeadReg.run twoOnesCounted).cost CostModel.size

-- Plain `decide` runs out of heartbeats elaborating the instance.
example : (dropDeadReg.run twoOnesCounted).cost CostModel.size
    < twoOnesCounted.cost CostModel.size := by
  decide +kernel

/-! ### Equivalent states

The sixteen states of `twoOnesCounted` fall into two classes: the counter never
reaches the output. `minimize` merges each class into one state, and with the
counter's register it drops the logic that advances it. -/

#eval (minimize.run twoOnesCounted).cost CostModel.size

example : (minimize.run twoOnesCounted).cost CostModel.size
    < twoOnesCounted.cost CostModel.size := by
  decide +kernel

end Term

end Mealy
