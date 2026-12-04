/-
Tea.lean  --  The root of the `Tea` library; `lake build` builds it. A TEA
program and the spec's loop (`/spec/README.md`, at the repo root), each as a
function into the kernel's `Mealy.Machine`. See docs/tea.md.

Programs here have host types, so nothing finite of the kernel applies: the
library imports no kernel module but `Mealy.Machine` and `Mealy.MachineLaws`.
-/
import Tea.Ports
import Tea.Program
import Tea.Loop
import Tea.LoopLaws
import Tea.Canvas
import Tea.Ask
import Tea.Data
import Tea.Wire
import Tea.Trace
import Tea.TraceGen
