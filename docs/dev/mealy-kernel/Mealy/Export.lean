import Mealy.Semantics

namespace Mealy

/-! ## Trace export

A trace as JSON text, so that `run` can serve as a reference for
implementations in other languages. The encoding is provisional: the record
format of the generalized-MVC replay-trace is not fixed (D-013). -/

/-- A value of a type code as JSON text: `unit` is `null`, a `prod` is a
    two-element array, a `sum` is `{"inl": v}` or `{"inr": v}`. -/
def Ty.toJson : (t : Ty) → t.denote → String
  | .unit,     _      => "null"
  | .sum a _,  .inl x => "{\"inl\": " ++ toJson a x ++ "}"
  | .sum _ b,  .inr y => "{\"inr\": " ++ toJson b y ++ "}"
  | .prod a b, v      => "[" ++ toJson a v.1 ++ ", " ++ toJson b v.2 ++ "]"

/-- The run of `m` on `xs` as a JSON array with one record
    `{"in": ..., "out": ...}` per tick. -/
def Term.traceJson {a b : Ty} (m : Term a b) (xs : List a.denote) : String :=
  let ticks := (xs.zip (m.run xs)).map fun (x, y) =>
    "{\"in\": " ++ a.toJson x ++ ", \"out\": " ++ b.toJson y ++ "}"
  "[" ++ ", ".intercalate ticks ++ "]"

end Mealy
