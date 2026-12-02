import Tea.Wire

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

/-- `traces/hand-written.jsonl`'s table through the spec's loop: each line's
    sent commands (tag, reply route, request) and `total` as output, and its
    "pending after" column as the tags in the `Loop` after each line. -/
example :
    let lines : List (Option (Arrival Msg Int) × Unit) :=
      [ (some (.dispatch (.ask 5)), ()), (some (.dispatch (.ask 7)), ()),
        (some (.reply 3 14), ()), (some (.reply 1 10), ()),
        (some (.reply 3 99), ()), (some (.reply 2 1), ()),
        (some (.reply 9 1), ()), (none, ()) ]
    (Loop.machine program).run lines
      = [ ⟨[⟨0, none, .hello⟩, ⟨1, some .answer, .double 5⟩, ⟨2, none, .log 5⟩],
           [], ⟨0⟩⟩,
          ⟨[⟨3, some .answer, .double 7⟩, ⟨4, none, .log 7⟩], [], ⟨0⟩⟩,
          ⟨[], [], ⟨14⟩⟩, ⟨[], [], ⟨24⟩⟩, ⟨[], [], ⟨24⟩⟩, ⟨[], [], ⟨24⟩⟩,
          ⟨[], [], ⟨24⟩⟩, ⟨[], [], ⟨24⟩⟩ ]
    ∧ (Loop.states program lines).map (·.pending.map (·.1))
      = [[1], [1, 3], [1], [], [], [], [], []] := by
  decide

/-- The asker on the wire: it accepts an integer on `/ask` and on `/answer`, and
    the level-input `null`. A doubling is `{"double": n}`, a note `{"log": n}`
    or `"hello"`. -/
def wire : Wire program where
  decodeMsg route value := match route, value.head with
    | "/ask", .int n => some (.ask n)
    | "/answer", .int m => some (.answer m)
    | _, _ => none
  decodeLevel level := match level.head with
    | .null => some ()
    | _ => none
  decodeOutcome
    | .answer, value => match value.head with
      | .int m => some m
      | _ => none
  encodeReq
    | .double n => .obj [("double", .int n)]
    | .log n => .obj [("log", .int n)]
    | .hello => .str "hello"
  encodeRoute
    | .answer => "/answer"
  encodeSubs subs := .list (subs.map nofun)
  encodeView view := .obj [("total", .int view.total)]
  decodeMsg_reply
    | .answer, value => by
      dsimp only
      generalize value.head = head
      cases head <;> rfl

end Tea.Ask
