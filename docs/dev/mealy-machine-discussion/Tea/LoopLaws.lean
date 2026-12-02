import Tea.Loop

namespace Tea

open Mealy

namespace Loop

/-! ## Laws of the loop

Facts about `Loop.step` for every program and every input, including what a
trace cannot show: `Loop`'s fields, and calls of `update` whose effect never
reaches an output. -/

variable {Msg Level Req Route Outcome Subs View : Type}
  {P : Program Msg Level Req Route Outcome Subs View}

/-! ### The shape of a step -/

/-- A step sends `unsent` and then some commands, tagged from `nextTag`. -/
theorem step_edgeOut (loop : Loop P.State Req Route)
    (arrival : Option (Arrival Msg Outcome)) (level : Level) :
    ∃ cmds, (step P loop arrival level).2.edgeOut
      = ((loop.unsent ++ cmds).zipIdx loop.nextTag).map
          fun (cmd, tag) => { tag, reply := cmd.reply, request := cmd.request } :=
  ⟨_, rfl⟩

/-- A step's `pending` is part of the old one, then the tag and route of each
    command it sent that wants a reply. -/
theorem step_pending (loop : Loop P.State Req Route)
    (arrival : Option (Arrival Msg Outcome)) (level : Level) :
    ∃ kept, kept.Sublist loop.pending ∧ (step P loop arrival level).1.pending
      = kept ++ (step P loop arrival level).2.edgeOut.filterMap
          fun s => s.reply.map (s.tag, ·) := by
  refine ⟨_, ?_, rfl⟩
  rcases arrival with _ | _ | ⟨tag, _⟩
  · exact List.Sublist.refl _
  · exact List.Sublist.refl _
  · simp only
    split <;> simp

theorem nextTag_le_of_mem_edgeOut (loop : Loop P.State Req Route)
    (arrival : Option (Arrival Msg Outcome)) (level : Level)
    {s : Sent Req Route} (hs : s ∈ (step P loop arrival level).2.edgeOut) :
    loop.nextTag ≤ s.tag := by
  obtain ⟨cmds, h⟩ := step_edgeOut loop arrival level
  rw [h, List.mem_map] at hs
  obtain ⟨⟨cmd, tag⟩, hmem, rfl⟩ := hs
  exact (List.mem_zipIdx hmem).1

theorem le_of_mem_filterMap_reply {l : List (Sent Req Route)} {n : Nat}
    (hl : ∀ s ∈ l, n ≤ s.tag) {p : Nat × Route}
    (hp : p ∈ l.filterMap fun s => s.reply.map (s.tag, ·)) : n ≤ p.1 := by
  obtain ⟨s, hs, h⟩ := List.mem_filterMap.1 hp
  cases hr : s.reply <;> simp [hr] at h
  exact h ▸ hl s hs

/-! ### What no trace can see: a reply is delivered exactly when it is owed -/

/-- A reply whose tag is not pending is a tick with no arrival: it is
    dropped. -/
theorem step_reply_unowed (loop : Loop P.State Req Route) {tag : Nat}
    (h : loop.pending.lookup tag = none) (value : Outcome) (level : Level) :
    step P loop (some (.reply tag value)) level = step P loop none level := by
  simp [step, h]

/-- A tick with no arrival calls no `update`: the program's state is
    unchanged. -/
theorem step_none_state (loop : Loop P.State Req Route) (level : Level) :
    (step P loop none level).1.state = loop.state := rfl

/-- A tick with no arrival sends `unsent`'s commands, and none of its own. -/
theorem step_none_sent (loop : Loop P.State Req Route) (level : Level) :
    (step P loop none level).2.edgeOut.map
        (fun s => ({ request := s.request, reply := s.reply } : Cmd Req Route))
      = loop.unsent := by
  simp only [step, List.append_nil, List.map_map]
  have : (loop.unsent.zipIdx loop.nextTag).map Prod.fst = loop.unsent := by
    rw [List.zipIdx_eq_zip_range', List.map_fst_zip (by simp)]
  exact this

/-- A tick with no arrival, once nothing is unsent, leaves `pending` as it
    was. -/
theorem step_none_pending (loop : Loop P.State Req Route) (level : Level)
    (h : loop.unsent = []) : (step P loop none level).1.pending = loop.pending := by
  simp [step, h]

/-- A reply whose tag is pending is the dispatch of its route's message,
    `onReply route value`, to the loop with that tag removed from `pending`:
    `update` is called with exactly that message. -/
theorem step_reply_owed (loop : Loop P.State Req Route) {tag : Nat} {route : Route}
    (h : loop.pending.lookup tag = some route) (value : Outcome) (level : Level) :
    step P loop (some (.reply tag value)) level
      = step P { loop with pending := loop.pending.filter (·.1 != tag) }
          (some (.dispatch (P.onReply route value))) level := by
  simp [step, h]

/-- A tag below `nextTag` and not pending stays so after any tick, so a reply
    to it from then on is dropped. -/
theorem step_settled (loop : Loop P.State Req Route) {tag : Nat}
    (hlt : tag < loop.nextTag) (h : loop.pending.lookup tag = none)
    (arrival : Option (Arrival Msg Outcome)) (level : Level) :
    tag < (step P loop arrival level).1.nextTag
      ∧ (step P loop arrival level).1.pending.lookup tag = none := by
  refine ⟨Nat.lt_of_lt_of_le hlt (Nat.le_add_right _ _), ?_⟩
  obtain ⟨kept, hkept, hp⟩ := step_pending loop arrival level
  rw [hp, List.lookup_append, List.lookup_eq_none_iff.2, List.lookup_eq_none_iff.2]
  · rfl
  · intro p hp
    have := le_of_mem_filterMap_reply
      (fun s hs => nextTag_le_of_mem_edgeOut loop arrival level hs) hp
    simpa using Nat.ne_of_lt (Nat.lt_of_lt_of_le hlt this)
  · exact fun p hp => List.lookup_eq_none_iff.1 h p (hkept.subset hp)

/-- A reply that is owed is delivered once: after it, its tag is not pending,
    provided the tag is below `nextTag`, as every pending tag of a loop run
    from `start` is. -/
theorem step_reply_owed_settles (loop : Loop P.State Req Route) {tag : Nat}
    {route : Route} (h : loop.pending.lookup tag = some route)
    (hlt : tag < loop.nextTag) (value : Outcome) (level : Level) :
    (step P loop (some (.reply tag value)) level).1.pending.lookup tag = none := by
  rw [step_reply_owed loop h]
  refine (step_settled { loop with pending := loop.pending.filter (·.1 != tag) }
    hlt ?_ _ _).2
  simp only [List.lookup_eq_none_iff, List.mem_filter]
  intro p ⟨_, hp⟩
  rw [bne_comm]; exact hp

/-! ### Tags -/

/-- A step's commands take the tags `nextTag`, `nextTag + 1`, and so on, in
    order. -/
theorem step_tags (loop : Loop P.State Req Route)
    (arrival : Option (Arrival Msg Outcome)) (level : Level) :
    (step P loop arrival level).2.edgeOut.map (·.tag)
      = List.range' loop.nextTag (step P loop arrival level).2.edgeOut.length := by
  obtain ⟨cmds, h⟩ := step_edgeOut loop arrival level
  rw [h, List.map_map, List.length_map, List.length_zipIdx]
  exact (List.zipIdx_eq_zip_range' ▸ List.map_snd_zip (by simp) :
    ((loop.unsent ++ cmds).zipIdx loop.nextTag).map Prod.snd = _)

/-- `nextTag` rises by the number of commands a step sends. -/
theorem step_nextTag (loop : Loop P.State Req Route)
    (arrival : Option (Arrival Msg Outcome)) (level : Level) :
    (step P loop arrival level).1.nextTag
      = loop.nextTag + (step P loop arrival level).2.edgeOut.length := rfl

/-- Over a run from any loop, the tags sent are `nextTag`, `nextTag + 1`, and
    so on, with no gap or repeat. -/
theorem runFrom_tags (loop : Loop P.State Req Route)
    (xs : List (Option (Arrival Msg Outcome) × Level)) :
    let tags := ((machine P).runFrom loop xs).flatMap (·.edgeOut.map (·.tag))
    tags = List.range' loop.nextTag tags.length := by
  induction xs generalizing loop with
  | nil => rfl
  | cons x xs ih =>
    show (step P loop x.1 x.2).2.edgeOut.map (·.tag)
        ++ ((machine P).runFrom (step P loop x.1 x.2).1 xs).flatMap _ = _
    rw [step_tags, ih, step_nextTag, List.range'_append_1]
    simp
    rfl

/-- Over a run from `start`, the tags sent are 0, 1, 2, and so on, with no gap
    or repeat. -/
theorem run_tags (xs : List (Option (Arrival Msg Outcome) × Level)) :
    let tags := ((machine P).run xs).flatMap (·.edgeOut.map (·.tag))
    tags = List.range tags.length := by
  intro tags
  rw [List.range_eq_range']
  exact runFrom_tags (start P) xs

theorem tags_sublist_of_filterMap_reply (l : List (Sent Req Route)) :
    ((l.filterMap fun s => s.reply.map (s.tag, ·)).map Prod.fst).Sublist
      (l.map (·.tag)) := by
  induction l with
  | nil => exact List.Sublist.refl _
  | cons s l ih => cases hr : s.reply <;> simp [hr, ih]

/-- Every pending tag is below `nextTag`, and no tag is pending twice. -/
def WellTagged {S : Type} (loop : Loop S Req Route) : Prop :=
  (∀ p ∈ loop.pending, p.1 < loop.nextTag) ∧ (loop.pending.map (·.1)).Nodup

/-- In a `WellTagged` loop a pending tag is below `nextTag`, as
    `step_reply_owed_settles` needs. -/
theorem WellTagged.lt_of_lookup {S : Type} {loop : Loop S Req Route}
    (h : loop.WellTagged) {tag : Nat} {route : Route}
    (hl : loop.pending.lookup tag = some route) : tag < loop.nextTag := by
  obtain ⟨_, _, he, -⟩ := List.lookup_eq_some_iff.1 hl
  exact h.1 (tag, route) (he ▸ List.mem_append_right _ List.mem_cons_self)

theorem wellTagged_start : (start P).WellTagged :=
  ⟨(fun _ h => nomatch h), List.nodup_nil⟩

theorem step_wellTagged {loop : Loop P.State Req Route} (h : loop.WellTagged)
    (arrival : Option (Arrival Msg Outcome)) (level : Level) :
    (step P loop arrival level).1.WellTagged := by
  obtain ⟨kept, hkept, hp⟩ := step_pending loop arrival level
  have hsent := tags_sublist_of_filterMap_reply (step P loop arrival level).2.edgeOut
  rw [step_tags] at hsent
  constructor
  · intro p hmem
    rw [hp, List.mem_append] at hmem
    rw [step_nextTag]
    rcases hmem with hmem | hmem
    · exact Nat.lt_of_lt_of_le (h.1 p (hkept.subset hmem)) (Nat.le_add_right _ _)
    · have := List.mem_range'_1.1 (hsent.subset (List.mem_map_of_mem hmem))
      omega
  · rw [hp, List.map_append, List.nodup_append]
    refine ⟨h.2.sublist (hkept.map _), (List.nodup_range' ..).sublist hsent, ?_⟩
    intro a ha b hb
    obtain ⟨p, hp1, rfl⟩ := List.mem_map.1 ha
    have h1 := h.1 p (hkept.subset hp1)
    have h2 := List.mem_range'_1.1 (hsent.subset hb)
    omega

/-- Every loop reached from `start` is `WellTagged`. -/
theorem states_wellTagged (xs : List (Option (Arrival Msg Outcome) × Level)) :
    ∀ loop ∈ states P xs, loop.WellTagged := by
  suffices ∀ (loop : Loop P.State Req Route), loop.WellTagged →
      ∀ l ∈ xs.scanl (fun loop (arrival, level) => (step P loop arrival level).1) loop,
        l.WellTagged from
    fun l hl => this _ wellTagged_start l (List.mem_of_mem_tail hl)
  intro loop h l hl
  induction xs generalizing loop with
  | nil => simp at hl; exact hl ▸ h
  | cons x xs ih =>
    rw [List.scanl_cons, List.mem_cons] at hl
    exact hl.elim (· ▸ h) (ih _ (step_wellTagged h x.1 x.2))

/-! ### Level: a tick with no arrival -/

/-- A tick with no arrival, once nothing is unsent, changes no state and sends
    nothing: it only reads the level-outputs. -/
theorem step_none_idle (loop : Loop P.State Req Route) (h : loop.unsent = [])
    (level : Level) :
    step P loop none level
      = (loop, { edgeOut := [], subscriptions := P.subscriptions loop.state level,
                 view := P.view loop.state level }) := by
  cases loop
  subst h
  simp [step]

theorem runFrom_eraseIdx_none (loop : Loop P.State Req Route)
    (xs ys : List (Option (Arrival Msg Outcome) × Level)) (level : Level)
    (h : loop.unsent = [] ∨ xs ≠ []) :
    ((machine P).runFrom loop (xs ++ (none, level) :: ys)).eraseIdx xs.length
      = (machine P).runFrom loop (xs ++ ys) := by
  induction xs generalizing loop with
  | nil =>
    show ((step P loop none level).2
      :: (machine P).runFrom (step P loop none level).1 ys).eraseIdx 0 = _
    rw [step_none_idle loop (h.resolve_right (by simp))]
    rfl
  | cons x xs ih =>
    show (step P loop x.1 x.2).2
        :: ((machine P).runFrom (step P loop x.1 x.2).1
          (xs ++ (none, level) :: ys)).eraseIdx xs.length
      = (step P loop x.1 x.2).2
        :: (machine P).runFrom (step P loop x.1 x.2).1 (xs ++ ys)
    exact congrArg _ (ih _ (.inl rfl))

/-- Removing a tick with no arrival from a run, unless it is the first tick
    and `init` has commands, removes its line and changes no other line. -/
theorem run_eraseIdx_none (xs ys : List (Option (Arrival Msg Outcome) × Level))
    (level : Level) (h : P.init.2 = [] ∨ xs ≠ []) :
    ((machine P).run (xs ++ (none, level) :: ys)).eraseIdx xs.length
      = (machine P).run (xs ++ ys) :=
  runFrom_eraseIdx_none (start P) xs ys level h

/-! ### Congruence: the loop around the program's machine

The spec's third depth: the program's machine with step 1 in front, step 3's
tags behind, and `nextTag` and `pending` as a register around both. -/

/-- Step 1, resolve, as a pure function beside the register
    `(nextTag, pending)`: the arrival becomes at most one message. -/
def resolve (onReply : Route → Outcome → Msg) :
    (Option (Arrival Msg Outcome) × Level) × (Nat × List (Nat × Route))
      → (Option Msg × Level) × (Nat × List (Nat × Route))
  | ((arrival, level), (nextTag, pending)) =>
    let (msg, pending) : Option Msg × List (Nat × Route) := match arrival with
      | none => (none, pending)
      | some (.dispatch msg) => (some msg, pending)
      | some (.reply tag value) => match pending.lookup tag with
        | some route => (some (onReply route value), pending.filter (·.1 != tag))
        | none => (none, pending)
    ((msg, level), (nextTag, pending))

/-- Step 3, send, as a pure function beside the register: each command takes
    the next tag, and each that wants a reply enters `pending`. The
    level-outputs pass through. -/
def send :
    (List (Cmd Req Route) × (Subs × View)) × (Nat × List (Nat × Route))
      → Output Req Route Subs View × (Nat × List (Nat × Route))
  | ((cmds, (subscriptions, view)), (nextTag, pending)) =>
    let edgeOut := (cmds.zipIdx nextTag).map
      fun (cmd, tag) => { tag, reply := cmd.reply, request := cmd.request }
    ({ edgeOut, subscriptions, view },
     (nextTag + edgeOut.length,
      pending ++ edgeOut.filterMap fun s => s.reply.map (s.tag, ·)))

/-- The loop around a program's machine `M`, built from `arr`, `seq`, `par`
    and `loopD`, with `(nextTag, pending)` as the register. -/
def around (onReply : Route → Outcome → Msg)
    (M : Machine (Option Msg × Level) (List (Cmd Req Route) × (Subs × View))) :
    Machine (Option (Arrival Msg Outcome) × Level) (Output Req Route Subs View) :=
  Machine.loopD (Nat × List (Nat × Route)) (0, [])
    (((Machine.arr (resolve onReply)).seq (M.par (Machine.arr id))).seq
      (Machine.arr send))

/-- The loop is the loop around the program's machine. -/
theorem machine_traceEq_around (P : Program Msg Level Req Route Outcome Subs View) :
    machine P ≈ around P.onReply P.toMachine :=
  Machine.TraceEq.of_map
    (fun loop => ((loop.nextTag, loop.pending),
      (((), ((loop.state, loop.unsent), ())), ())))
    rfl
    (by
      rintro loop ⟨_ | _ | ⟨tag, _⟩, level⟩
      · exact ⟨rfl, rfl⟩
      · exact ⟨rfl, rfl⟩
      · cases h : loop.pending.lookup tag <;>
          simp only [machine, around, step, resolve, send, Machine.loopD,
            Machine.seq, Machine.par, Machine.arr, h] <;>
          exact ⟨rfl, rfl⟩)

/-- The loop around `≈` machines is `≈`. -/
theorem around_congr (onReply : Route → Outcome → Msg)
    {M N : Machine (Option Msg × Level) (List (Cmd Req Route) × (Subs × View))}
    (h : M ≈ N) : around onReply M ≈ around onReply N :=
  Machine.loopD_congr (Machine.seq_congr
    (Machine.seq_congr (Machine.TraceEq.refl _)
      (Machine.par_congr h (Machine.TraceEq.refl _)))
    (Machine.TraceEq.refl _))

/-- Two programs whose machines are `≈` and whose `onReply` are equal have
    loops that are `≈`: equal outputs on every input list. -/
theorem machine_congr {P Q : Program Msg Level Req Route Outcome Subs View}
    (h : P.toMachine ≈ Q.toMachine) (hr : P.onReply = Q.onReply) :
    machine P ≈ machine Q := by
  refine (machine_traceEq_around P).trans (.trans ?_ (machine_traceEq_around Q).symm)
  rw [hr]
  exact around_congr Q.onReply h

end Loop

end Tea
