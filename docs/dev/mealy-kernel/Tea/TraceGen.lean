import Tea.Trace
import Tea.Canvas
import Tea.Ask

namespace Tea.TraceGen

open Tea.Trace

/-! ## Generated traces

The inputs of `/spec/<program>/traces/*.jsonl` other than `hand-written.jsonl`:
for each program a few runs, each from a fixed seed and named for what it is
for, aimed at where a binding that read the spec differently would diverge.
`Wire.generate` runs each beside the loop and records the loop's outputs. -/

/-- A uniform integer from `lo` to `hi`. -/
def randInt (g : StdGen) (lo hi : Int) : Int × StdGen :=
  let (n, g) := randNat g 0 (hi - lo).toNat
  (lo + n, g)

/-- One of `xs`, uniformly. -/
def pick {α : Type} [Inhabited α] (g : StdGen) (xs : List α) : α × StdGen :=
  let (i, g) := randNat g 0 (xs.length - 1)
  (xs.getD i default, g)

/-- One of `choices`, each as likely as its weight. -/
def weighted {α : Type} [Inhabited α] (g : StdGen) (choices : List (Nat × α)) :
    α × StdGen :=
  let (r, g) := randNat g 0 ((choices.map (·.1)).sum - 1)
  let rec go (r : Nat) : List (Nat × α) → α
    | [] => default
    | (w, a) :: rest => if r < w then a else go (r - w) rest
  (go r choices, g)

namespace Canvas

open Tea.Canvas

instance : Inhabited Key := ⟨.toggle⟩

def keys : List Key := [.toggle, .resume, .step, .help]

def keyName : Key → String
  | .toggle => "toggle" | .resume => "resume" | .step => "step" | .help => "help"

def now (n : Int) : Data := .obj [("now", .int n)]

def press (key : Key) : Option EdgeIn := some (.dispatch "/key" (.str (keyName key)))

/-- The generator's state: its random numbers, the last clock reading, the keys
    still to press in a run of one key, and which key has been pressed in which
    state (paused, help). -/
structure Gen where
  rng : StdGen
  clock : Int := 5000
  run : List Key := []
  covered : List (Key × Bool × Bool) := []

abbrev L := Loop State Data String

def paused (loop : L) : Bool := loop.state.frozen.isSome

def inBound (loop : L) : Bool :=
  loop.state.origin.natAbs ≤ Data.Raw.maxInt &&
    (loop.state.frozen.all (·.natAbs ≤ Data.Raw.maxInt))

/-- A key or nothing, the key three times in four. -/
def keyOrNone (g : StdGen) : Option Key × StdGen :=
  let (arrive, g) := randNat g 0 3
  let (key, g) := pick g keys
  (if arrive == 0 then none else some key, g)

/-- A clock that jumps forward, runs backwards, or stands still. -/
def jumpy (s : Gen) (_ : L) : (Option EdgeIn × Data) × Gen :=
  let (key, g) := keyOrNone s.rng
  let (range, g) := pick g
    [(1, 20), (1000, 10000000), (-20, -1), (-10000000, -1000), (0, 0)]
  let (delta, g) := randInt g range.1 range.2
  ((key.bind press, now (s.clock + delta)), { s with rng := g, clock := s.clock + delta })

/-- Readings near either end of the spec's bound, negative ones, and zero. Draws
    whose outputs or state would pass the bound are drawn again. -/
def extreme (s : Gen) (_ : L) : (Option EdgeIn × Data) × Gen :=
  let (key, g) := keyOrNone s.rng
  let m : Int := Data.Raw.maxInt
  let (range, g) := pick g [(m - 100, m), (-m, -m + 100), (-1000, -1), (0, 0)]
  let (reading, g) := randInt g range.1 range.2
  ((key.bind press, now reading), { s with rng := g, clock := reading })

/-- Runs of four to nine presses of one key, the clock moving a little each. -/
def runs (s : Gen) (_ : L) : (Option EdgeIn × Data) × Gen :=
  let (run, g) := match s.run with
    | [] =>
      let (key, g) := pick s.rng keys
      let (length, g) := randNat g 4 9
      (List.replicate length key, g)
    | run => (run, s.rng)
  let (delta, g) := randInt g 1 40
  ((press run.head!, now (s.clock + delta)),
   { s with rng := g, clock := s.clock + delta, run := run.tail })

/-- A key not yet pressed in the loop's state, if there is one; else any key or
    nothing. -/
def everyState (s : Gen) (loop : L) : (Option EdgeIn × Data) × Gen :=
  let here := (paused loop, loop.state.help)
  let fresh := keys.filter fun k => !s.covered.contains (k, here)
  let (key, g) := match fresh with
    | [] => keyOrNone s.rng
    | _ =>
      let (key, g) := pick s.rng fresh
      (some key, g)
  let (delta, g) := randInt g 1 40
  let covered := match key with
    | some k => (k, here) :: s.covered
    | none => s.covered
  ((key.bind press, now (s.clock + delta)),
   { s with rng := g, clock := s.clock + delta, covered })

def run (next : Gen → L → (Option EdgeIn × Data) × Gen) (seed lines : Nat) :
    Except String (List Line) :=
  wire.generate next (fun s _ => s) inBound { rng := mkStdGen seed } lines

def files : List (String × Except String (List Line)) :=
  [ ("clock-jumps-and-runs-backwards", run jumpy 1 30),
    ("readings-negative-and-near-the-bound", run extreme 2 30),
    ("long-runs-of-one-key", run runs 3 40),
    ("every-key-in-every-state", run everyState 4 40) ]

end Canvas

namespace Ask

open Tea.Ask

/-- The generator's state: its random numbers, the `n` of each doubling by its
    tag, the tags of commands that wanted no reply, and the tags answered. -/
structure Gen where
  rng : StdGen
  asked : List (Nat × Int) := []
  noReply : List Nat := []
  answered : List Nat := []

abbrev L := Loop Int Data String

/-- What a line does: an ask; an owed reply, to any pending tag or to one not
    the oldest; a second reply; a reply to a command that wanted none; a reply
    to a tag not yet sent; a dispatch on `/answer`; nothing. -/
inductive Action where
  | ask | owed | owedLate | again | unwanted | neverSent | onRoute | nothing
  deriving Inhabited, BEq

def reply (tag : Nat) (value : Int) : Option EdgeIn := some (.reply tag (.int value))

/-- The input for `action`, or for `ask` when the action has nothing to aim
    at. -/
def act (s : Gen) (loop : L) (action : Action) : Option EdgeIn × StdGen :=
  let g := s.rng
  let ask (g : StdGen) :=
    let (n, g) := randInt g (-99) 99
    (some (.dispatch "/ask" (.int n)), g)
  match action with
  | .ask => ask g
  | .owed => match loop.pending.map (·.1) with
    | [] => ask g
    | tags =>
      let (tag, g) := pick g tags
      (reply tag (2 * (s.asked.lookup tag).getD 0), g)
  | .owedLate => match loop.pending.map (·.1) with
    | _ :: tags@(_ :: _) =>
      let (tag, g) := pick g tags
      (reply tag (2 * (s.asked.lookup tag).getD 0), g)
    | _ => ask g
  | .again => match s.answered with
    | [] => ask g
    | tags =>
      let (tag, g) := pick g tags
      let (value, g) := randInt g (-99) 99
      (reply tag value, g)
  | .unwanted => match s.noReply with
    | [] => ask g
    | tags =>
      let (tag, g) := pick g tags
      let (value, g) := randInt g (-99) 99
      (reply tag value, g)
  | .neverSent =>
    let (ahead, g) := randNat g 0 20
    let (value, g) := randInt g (-99) 99
    (reply (loop.nextTag + ahead) value, g)
  | .onRoute =>
    let (m, g) := randInt g (-99) 99
    (some (.dispatch "/answer" (.int m)), g)
  | .nothing => (none, g)

def next (weights : List (Nat × Action)) (s : Gen) (loop : L) :
    (Option EdgeIn × Data) × Gen :=
  let (action, g) := weighted s.rng weights
  let (edgeIn, g) := act { s with rng := g } loop action
  ((edgeIn, .null), { s with rng := g })

/-- What a line tells the generator: the doublings and notes it sent, and the
    tag it answered. -/
def seen (s : Gen) (line : Line) : Gen :=
  let sent : List (Nat × Option Int) := match line.edgeOut.head with
    | .list items => items.filterMap fun (item : Data) => match item.head with
      | .obj [("reply", reply), ("request", request), ("tag", tag)] =>
        match tag.head, reply.head, request.head with
        | .int tag, .str _, .obj [("double", n)] => match n.head with
          | .int n => some (tag.toNat, some n)
          | _ => none
        | .int tag, .null, _ => some (tag.toNat, none)
        | _, _, _ => none
      | _ => none
    | _ => []
  let answered := match line.edgeIn with
    | some (.reply tag _) =>
      if s.asked.any (·.1 == tag.toNat) && !s.answered.contains tag.toNat
      then [tag.toNat] else []
    | _ => []
  { s with
    asked := s.asked ++ sent.filterMap fun (tag, n) => n.map (tag, ·)
    noReply := s.noReply ++ sent.filterMap fun (tag, n) => if n.isNone then some tag else none
    answered := s.answered ++ answered }

def run (weights : List (Nat × Action)) (seed lines : Nat) : Except String (List Line) :=
  wire.generate (next weights) seen (fun _ => true) { rng := mkStdGen seed } lines

def files : List (String × Except String (List Line)) :=
  [ ("replies-out-of-order",
      run [(4, .ask), (4, .owedLate), (1, .owed), (2, .nothing)] 11 30),
    ("replies-nobody-is-owed",
      run [(3, .ask), (2, .owed), (2, .again), (2, .unwanted), (1, .neverSent),
           (1, .nothing)] 12 30),
    ("dispatches-on-the-reply-route",
      run [(3, .ask), (3, .onRoute), (2, .owed), (2, .nothing)] 13 30),
    ("many-commands-tags-past-100", run [(8, .ask), (1, .owed), (1, .nothing)] 14 64) ]

end Ask

end Tea.TraceGen
