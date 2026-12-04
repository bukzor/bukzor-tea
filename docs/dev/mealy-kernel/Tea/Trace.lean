import Tea.Wire

namespace Tea

/-! ## Traces

The spec's "The trace format" and "Replaying a trace" (`/spec/README.md`): one
line per call of the loop's `step`, read from and written as `Data`. -/

/-- One line of a trace: what a call of `step` was given and returned. -/
structure Trace.Line where
  edgeIn : Option EdgeIn
  levelIn : Data
  /-- A list of `{"tag", "reply", "request"}`. -/
  edgeOut : Data
  subscriptions : Data
  view : Data
  deriving DecidableEq

namespace Trace

def edgeInToData : Option EdgeIn → Data
  | none => .null
  | some (.dispatch route value) =>
    .obj [("dispatch", .obj [("route", .str route), ("value", value)])]
  | some (.reply tag value) =>
    .obj [("reply", .obj [("tag", .int tag), ("value", value)])]

def edgeInOfData (d : Data) : Except String (Option EdgeIn) :=
  match d.head with
  | .null => pure none
  | .obj [("dispatch", m)] => match m.head with
    | .obj [("route", route), ("value", value)] => match route.head with
      | .str route => pure (some (.dispatch route value))
      | _ => throw s!"a route that is not a string: {repr route}"
    | _ => throw s!"a dispatch that is not \{\"route\", \"value\"}: {repr m}"
  | .obj [("reply", r)] => match r.head with
    | .obj [("tag", tag), ("value", value)] => match tag.head with
      | .int tag => pure (some (.reply tag value))
      | _ => throw s!"a tag that is not an integer: {repr tag}"
    | _ => throw s!"a reply that is not \{\"tag\", \"value\"}: {repr r}"
  | _ => throw s!"an edge_in that is not null, a dispatch or a reply: {repr d}"

/-- A line from its record, `{"edge_in", "level_in", "edge_out", "level_out"}`. -/
def Line.ofData (d : Data) : Except String Line :=
  match d.head with
  | .obj [("edge_in", edgeIn), ("edge_out", edgeOut), ("level_in", levelIn),
          ("level_out", levelOut)] => match levelOut.head with
    | .obj [("subscriptions", subscriptions), ("view", view)] => do
      pure { edgeIn := ← edgeInOfData edgeIn, levelIn, edgeOut, subscriptions, view }
    | _ => throw s!"a level_out that is not \{\"subscriptions\", \"view\"}: {repr levelOut}"
  | _ => throw "not an object of edge_in, level_in, edge_out and level_out"

/-- The line as JSON text, its keys in the order of the spec's table. Fails on
    an integer outside the spec's bound. -/
def Line.toJson (l : Line) : Except String String := do
  return "{\"edge_in\": " ++ (← (edgeInToData l.edgeIn).toJson) ++
    ", \"level_in\": " ++ (← l.levelIn.toJson) ++
    ", \"edge_out\": " ++ (← l.edgeOut.toJson) ++
    ", \"level_out\": {\"subscriptions\": " ++ (← l.subscriptions.toJson) ++
    ", \"view\": " ++ (← l.view.toJson) ++ "}}"

/-- The spec's report: the first line whose output was not the trace's. -/
structure Divergence where
  line : Nat
  /-- `edge_out`, `subscriptions` or `view`. -/
  differed : String
  ours : Data
  trace : Data

instance : ToString Divergence where
  toString d := s!"line {d.line}: {d.differed} differs\n  step:  {repr d.ours}\n  trace: {repr d.trace}"

end Trace

open Trace

namespace Wire

variable {Msg Level Req Route Outcome Subs View : Type}
  {P : Program Msg Level Req Route Outcome Subs View}

/-- One call of the loop over `Data`, as a trace line. -/
def record (W : Wire P) (loop : Loop P.State Data String) (edgeIn : Option EdgeIn)
    (levelIn : Data) : Loop P.State Data String × Line :=
  let (loop, out) := W.step loop edgeIn levelIn
  (loop, { edgeIn, levelIn, edgeOut := .list (out.edgeOut.map Sent.toData),
           subscriptions := out.subscriptions, view := out.view })

/-- The spec's replay, from `loop`, numbering lines from `n`: the first
    divergence, or `none` if every line is reproduced. -/
def replayFrom (W : Wire P) (loop : Loop P.State Data String) (n : Nat) :
    List Line → Option Divergence
  | [] => none
  | r :: rest =>
    let (loop, ours) := W.record loop r.edgeIn r.levelIn
    if ours.edgeOut ≠ r.edgeOut then some ⟨n, "edge_out", ours.edgeOut, r.edgeOut⟩
    else if ours.subscriptions ≠ r.subscriptions then
      some ⟨n, "subscriptions", ours.subscriptions, r.subscriptions⟩
    else if ours.view ≠ r.view then some ⟨n, "view", ours.view, r.view⟩
    else W.replayFrom loop (n + 1) rest

/-- The spec's replay of a trace, from `start`, lines numbered from 1. -/
def replay (W : Wire P) (lines : List Line) : Option Divergence :=
  W.replayFrom W.start 1 lines

/-- `n` lines of a run from `start`, the generator beside the loop. `next`
    chooses each input from the generator's state and the loop's; `seen` shows
    the generator the line that input gave. An input is drawn again, at most 100
    times, if its line holds an integer past the spec's bound or its loop fails
    `keep`. -/
def generate {σ : Type} (W : Wire P)
    (next : σ → Loop P.State Data String → (Option EdgeIn × Data) × σ)
    (seen : σ → Line → σ) (keep : Loop P.State Data String → Bool) (g : σ)
    (n : Nat) : Except String (List Line) :=
  go W.start g n
where
  go (loop : Loop P.State Data String) (g : σ) : Nat → Except String (List Line)
    | 0 => pure []
    | n + 1 => do
      let (loop, line, g) ← draw loop g 100
      return line :: (← go loop (seen g line) n)
  draw (loop : Loop P.State Data String) (g : σ) :
      Nat → Except String (Loop P.State Data String × Line × σ)
    | 0 => throw "no input in 100 draws stays within the spec's bound"
    | k + 1 =>
      let ((edgeIn, levelIn), g) := next g loop
      let (loop', line) := W.record loop edgeIn levelIn
      if (line.toJson matches .ok _) && keep loop' then pure (loop', line, g)
      else draw loop g k

end Wire

end Tea
