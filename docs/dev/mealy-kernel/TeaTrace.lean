/-
TeaTrace.lean  --  The `TeaTrace` executable: replays the spec's trace files
(`/spec/<program>/traces/*.jsonl`, at the repo root) through the Lean loop, and
writes the generated ones. `lake test` runs `TeaTrace test ../../../spec`. See
docs/tea.md.

    lake exe TeaTrace replay TRACE.jsonl...   replay each, by the spec's procedure
    lake exe TeaTrace generate SPEC_DIR       write the generated traces
    lake exe TeaTrace test SPEC_DIR           check the generated traces are what
                                              `generate` writes, then replay
                                              every trace under SPEC_DIR

The program of a trace is the one its directory names. This file alone imports
core's `Lean.Data.Json`, to read traces.
-/
import Lean.Data.Json
import Tea

open Tea Tea.Trace

/-- Parsed JSON as `Data`. A number with a fraction or an exponent is not
    data. -/
partial def dataOfJson : Lean.Json → Except String Data
  | .null => pure .null
  | .bool b => pure (.bool b)
  | .num ⟨n, 0⟩ => pure (.int n)
  | .num n => throw s!"a number with a fraction or an exponent: {n}"
  | .str s => pure (.str s)
  | .arr items => return .list (← items.toList.mapM dataOfJson)
  | .obj entries =>
    return .obj (← entries.toList.mapM fun (k, v) => return (k, ← dataOfJson v))

/-- What the executable needs of one program: its replay, and its generated
    traces by file name. -/
structure Subject where
  replay : List Line → Option Divergence
  generated : List (String × Except String (List Line))

def subjects : List (String × Subject) :=
  [ ("canvas", ⟨Canvas.wire.replay, TraceGen.Canvas.files⟩),
    ("ask", ⟨Ask.wire.replay, TraceGen.Ask.files⟩) ]

def subject? (program : String) : Option Subject := subjects.lookup program

/-- Each generated trace's path under `spec`, and its text. -/
def generatedFiles (spec : System.FilePath) :
    Except String (List (System.FilePath × String)) :=
  subjects.flatMap (fun (program, s) => s.generated.map (program, ·)) |>.mapM
    fun (program, name, lines) => do
      let lines ← lines.mapError (s!"{program}/{name}: " ++ ·)
      let text ← lines.mapM Line.toJson
      return (spec / program / "traces" / s!"{name}.jsonl",
              String.join (text.map (· ++ "\n")))

/-- The lines of a trace file, each parsed into a `Line`. -/
def readTrace (path : System.FilePath) : IO (Except String (List Line)) := do
  let text ← IO.FS.readFile path
  let lines := (text.splitOn "\n").dropLast
  return lines.zipIdx.mapM fun (line, i) =>
    match Lean.Json.parse line >>= dataOfJson >>= Line.ofData with
    | .ok l => pure l
    | .error e => throw s!"line {i + 1}: {e}"

/-- Replay one trace file. Prints `PATH: ok`, or the spec's report. -/
def replayFile (path : System.FilePath) : IO Bool := do
  let some program := path.parent.bind (·.parent) |>.bind (·.fileName)
    | IO.println s!"{path}: no program directory"; return false
  let some subject := subject? program
    | IO.println s!"{path}: no program named {program}"; return false
  match ← readTrace path with
  | .error e => IO.println s!"{path}: {e}"; return false
  | .ok lines => match subject.replay lines with
    | none => IO.println s!"{path}: ok"; return true
    | some d => IO.println s!"{path}: {d}"; return false

/-- Every trace file under `spec/*/traces/`, sorted. -/
def traceFiles (spec : System.FilePath) : IO (List System.FilePath) := do
  let mut files := #[]
  for program in ← spec.readDir do
    let traces := program.path / "traces"
    if ← traces.isDir then
      for entry in ← traces.readDir do
        if entry.path.extension == some "jsonl" then
          files := files.push entry.path
  return files.toList.mergeSort (·.toString ≤ ·.toString)

/-- Replay `paths` in order, stopping at the first that does not replay. -/
def replayAll : List System.FilePath → IO UInt32
  | [] => pure 0
  | path :: rest => do
    if ← replayFile path then replayAll rest else pure 1

/-- Write every generated trace under `spec`. -/
def generate (spec : System.FilePath) : IO UInt32 := do
  match generatedFiles spec with
  | .error e => IO.println e; return 1
  | .ok files =>
    for (path, text) in files do
      IO.FS.writeFile path text
      IO.println s!"{path}: written"
    return 0

/-- Whether each generated trace under `spec` is what the generator now
    writes. -/
def compareGenerated (spec : System.FilePath) : IO Bool := do
  match generatedFiles spec with
  | .error e => IO.println e; return false
  | .ok files =>
    let mut same := true
    for (path, text) in files do
      if !(← path.pathExists) then
        IO.println s!"{path}: missing; run TeaTrace generate"
        same := false
      else if (← IO.FS.readFile path) != text then
        IO.println s!"{path}: differs from what the generator writes"
        same := false
      else IO.println s!"{path}: regenerated, the same"
    return same

def main : List String → IO UInt32
  | "replay" :: paths@(_ :: _) => replayAll (paths.map System.FilePath.mk)
  | ["generate", spec] => generate spec
  | ["test", spec] => do
    if !(← compareGenerated spec) then return 1
    replayAll (← traceFiles spec)
  | _ => do
    IO.eprintln "usage: TeaTrace (replay TRACE.jsonl... | generate SPEC_DIR | test SPEC_DIR)"
    return 2
