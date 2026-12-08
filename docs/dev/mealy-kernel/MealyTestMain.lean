import MealyTest
import TeaTrace.Spec

/-! `lake test`: building this checks every law of `MealyTest.lean`; running it
replays each trace under `/spec/` against the program it is of
(`TeaTrace/Spec.lean`), and fails if one does not replay. It is run each time,
so a trace changed alone is replayed. `lake test -- DIR` replays the traces
under `DIR` in place of `/spec/`: an export of a commit's `spec/`, while the
working tree's is being changed. -/

def main (args : List String) : IO Unit :=
  match args with
  | [] => TeaTrace.replaySpec
  | dir :: _ => TeaTrace.replaySpec dir
