import TeaTrace.CounterAndBook
import TeaTrace.Ask
import TeaTrace.Canvas
import TeaTrace.HeldAgain

/-! ## The traces under `/spec/`

`python/traces.py`: each trace under `/spec/*/traces/`, and the program whose
run it records. `replaySpec` replays each against its program. -/

namespace TeaTrace
open Lean

/-- A program a trace is replayed against, by the name its monitor has. -/
structure Program where
  name : String
  /-- The lines of a trace of the program's run, replayed against it. -/
  replay : Array String → Except String Replayed

/-- The program whose run is the machine `P`, of the wiring `w`. -/
def Program.of {M C U V : Type} (name : String) (P : Tea.Machine M C U V)
    (w : Wiring M C U V) : Program :=
  ⟨name, TeaTrace.replay P w⟩

/-- `fixtures.HeldAgain()`. -/
def heldAgain : Program :=
  .of "held-again" (HeldAgain.running HeldAgain.heldAgain) HeldAgain.wiring

/-- `fixtures.HeldAgainWithinAnEvent()`. -/
def heldAgainWithinAnEvent : Program :=
  .of "held-again-within-an-event" (HeldAgain.running HeldAgain.heldAgainWithinAnEvent)
    HeldAgain.wiring

/-- `tea.MachinePair(counter.Counter(), book.Book())`. -/
def counterAndBook : Program :=
  .of "counter-and-book" CounterAndBook.running CounterAndBook.wiring

/-- `ask.Asker()`. -/
def asker : Program := .of "asker" Ask.running Ask.wiring

/-- `tea.MachinePair(ask.Asker(), ask.Asker())`. -/
def askers : Program := .of "askers" Ask.runningAskers Ask.wiringAskers

/-- `canvas.CANVAS`. -/
def canvas : Program := .of "canvas" Canvas.running Canvas.wiring

/-- Each program a trace may be replayed against. -/
def programs : List Program := [heldAgain, heldAgainWithinAnEvent, counterAndBook, asker, askers,
  canvas]

/-- `traces.py`'s `TRACES`: each trace, by its path under `/spec/`, and the
    program that replays it; `none` for one not yet replayed. -/
def traces : List (String × Option Program) :=
  [("ask/traces/asked-twice.jsonl", some asker),
   ("ask/traces/two-side-by-side.jsonl", some askers),
   ("canvas/traces/run-pause-step.jsonl", some canvas),
   ("canvas/traces/key-and-frame-together.jsonl", some canvas),
   ("counter-and-book/traces/clicked-up-up-down.jsonl", some counterAndBook),
   ("held-again/traces/a-tick-then-held-again.jsonl", some heldAgain),
   ("held-again/traces/held-again-within-an-event.jsonl", some heldAgainWithinAnEvent)]

/-- What a replay found, a line for each divergence; `none` if every record
    agreed. -/
def Replayed.disagreement (r : Replayed) : Option String :=
  if r.divergences.isEmpty then none
  else some <| "\n".intercalate <| r.divergences.map fun d =>
    s!"line {d.line}: {d.record.compress}\n  the machine gave {d.gave.compress}"

/-- The repository's `/spec/`, from this package's root, where `lake` runs. -/
def specDir : System.FilePath := "../../../spec"

/-- Each file under `spec/*/traces/`, by its path under `spec`, in order. -/
def traceFiles (spec : System.FilePath) : IO (List String) := do
  let mut found := #[]
  for program in ← spec.readDir do
    if ← (program.path / "traces").isDir then
      for trace in ← (program.path / "traces").readDir do
        found := found.push s!"{program.fileName}/traces/{trace.fileName}"
  return found.toList.mergeSort (· ≤ ·)

/-- Replays each file under `spec/*/traces/` against the program `traces` names
    for it, and prints what each gave. Fails, saying which, at a divergence, at
    a line it cannot read, at a file `traces` does not name, and at a trace
    `traces` names that is no file. A trace `traces` names as not yet replayed
    is listed as such. -/
def replaySpec (spec : System.FilePath := specDir) : IO Unit := do
  let files ← traceFiles spec
  let mut failures := #[]
  for file in files do
    match traces.lookup file with
    | none => failures := failures.push s!"{file}: no program replays it: name it in `traces`"
    | some none => IO.println s!"{file}: not yet replayed"
    | some (some program) =>
      match program.replay (← IO.FS.lines (spec / file)) with
      | .error e => failures := failures.push s!"{file}: {e}"
      | .ok r =>
        match r.disagreement with
        | some d => failures := failures.push s!"{file}, against {program.name}:\n{d}"
        | none => IO.println s!"{file}: {r.records} records agree with {program.name}"
  for (file, _) in traces do
    if !files.contains file then
      failures := failures.push s!"{file}: named in `traces`, and no file"
  unless failures.isEmpty do
    throw <| IO.userError <| "\n".intercalate failures.toList

end TeaTrace
