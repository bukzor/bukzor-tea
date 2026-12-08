/-
Mealy.lean  --  The library root; `lake build` builds it. See CLAUDE.md and
docs/laws.md for what is proved and tested.

  * the Mealy machine as a record over any types, with trace equivalence,
    bisimulation, and timing-tolerant equivalence (`Delayed`)
  * four combinators over a closed universe of finite types
  * one semantics (every term denotes a record)
  * laws stated as trace equivalence, tested and proved
  * a normal form (single Mealy machine) and a verified-pass interface

TODO marks design work still owed.
Modules are ordered so that each depends only on the ones above it.

Property testing lives in `MealyTest.lean` (needs Plausible); run `lake test`.
-/
import Mealy.Machine
import Mealy.MachineLaws
import Mealy.Each
import Mealy.Timing
import Mealy.Ty
import Mealy.Fn
import Mealy.Term
import Mealy.Derived
import Mealy.Semantics
import Mealy.Equiv
import Mealy.Laws
import Mealy.Normalize
import Mealy.Opt
import Mealy.Export
import Mealy.Example
