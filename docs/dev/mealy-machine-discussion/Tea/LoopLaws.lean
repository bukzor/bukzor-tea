import Tea.Loop

namespace Tea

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

end Loop

end Tea
