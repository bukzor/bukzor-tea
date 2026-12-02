import Tea.Program

namespace Tea.Ask

/-! ## The asker

The program of `/spec/ask/README.md`, typed. It reads no level-input, so it is
TEA proper (`Level = Unit`). Its one reply route is `/answer`, and it
subscribes to nothing, so its `subscriptions` is always the empty list. -/

inductive Msg where
  | ask (n : Int)
  | answer (m : Int)
  deriving DecidableEq, Repr

inductive Req where
  | double (n : Int)
  | log (n : Int)
  | hello
  deriving DecidableEq, Repr

inductive Route where
  | answer
  deriving DecidableEq, Repr

structure View where
  total : Int
  deriving DecidableEq, Repr

def program : Program Msg Unit Req Route Int (List Empty) View where
  State := Int
  init := (0, [⟨.hello, none⟩])
  update := fun total msg _ => match msg with
    | .ask n => (total, [⟨.double n, some .answer⟩, ⟨.log n, none⟩])
    | .answer m => (total + m, [])
  subscriptions := fun _ _ => []
  view := fun total _ => ⟨total⟩
  onReply := fun .answer m => .answer m

/-- The first rows of `traces/hand-written.jsonl`'s table, without tags: two
    asks send `init`'s command first and then each ask's two, in order, and an
    answer of 14 (the reply to the second ask, as `onReply` delivers it) is
    totalled. -/
example :
    program.toMachine.run
      [(some (.ask 5), ()), (some (.ask 7), ()),
       (some (program.onReply .answer 14), ())]
    = [ ([⟨.hello, none⟩, ⟨.double 5, some .answer⟩, ⟨.log 5, none⟩], [], ⟨0⟩),
        ([⟨.double 7, some .answer⟩, ⟨.log 7, none⟩], [], ⟨0⟩),
        ([], [], ⟨14⟩) ] := by
  decide

end Tea.Ask
