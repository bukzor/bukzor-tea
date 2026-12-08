import TeaTrace.Spec

/-! `lake exe tea-replay PROGRAM FILE...`: replays each file against the program
named, prints each divergence, and how many records of how many files agreed.
Exits 0 if every record agreed, 1 if not, and 2 if it was asked for nothing it
knows. -/

open TeaTrace

def main (args : List String) : IO UInt32 := do
  let names := programs.map (·.name)
  let (name :: files@(_ :: _)) := args
    | IO.eprintln s!"usage: tea-replay PROGRAM FILE..., where PROGRAM is one of {names}"
      return 2
  let some program := programs.find? (·.name == name)
    | IO.eprintln s!"{name} is no program: one of {names}"
      return 2
  let mut records := 0
  let mut agreed := 0
  let mut filesAgreed := 0
  for file in files do
    match program.replay (← IO.FS.lines file) with
    | .error e => IO.eprintln s!"{file}: {e}"
    | .ok r =>
      records := records + r.records
      agreed := agreed + (r.records - r.divergences.length)
      match r.disagreement with
      | some d => IO.eprintln s!"{file}:\n{d}"
      | none => filesAgreed := filesAgreed + 1
  IO.println s!"{agreed} of {records} records agreed, in {filesAgreed} of {files.length} files"
  return if filesAgreed == files.length then 0 else 1
