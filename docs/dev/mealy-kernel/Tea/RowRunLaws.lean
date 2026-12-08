import Tea.RowRun
import Tea.RunTerm

/-! ## The run of a row, proved

PAR_RUN: `Run_row`, the run of a row is its parts' runs side by side
(`Tea/RowRun.lean` defines both sides). The proof relates the two states
(`Related`) and closes by `Mealy.Machine.Bisim.sound`. At an event, the row's
run offers each part's messages as a block at that part's index, the blocks in
the parts' order (`offers_row`); its turns over part `i`'s block are part `i`'s
run's turns, each output given beside the others' latest (`foldl_turn_row`).
Part `i`'s subscription is held by each output of the row's event exactly when
it is held by each of part `i`'s (`fold_thru`), so rule 5 keeps its machine in
both or in neither. -/

namespace Tea.RowRun

/-! ### A row of states with one replaced -/

section Upd
variable {n : Nat} {S : Fin n → Type}

/-- At its index, a row with `x` there is `x`. -/
theorem upd_self (s : ∀ i, S i) (i : Fin n) (x : S i) : upd s i x i = x := by
  simp [upd]

/-- At another index, a row with `x` at `i` is the row. -/
theorem upd_other (s : ∀ i, S i) {i j : Fin n} (x : S i) (h : i ≠ j) : upd s i x j = s j := by
  simp [upd, h]

/-- Putting `x` then `y` at one index is putting `y` there. -/
theorem upd_upd (s : ∀ i, S i) (i : Fin n) (x y : S i) : upd (upd s i x) i y = upd s i y := by
  funext j
  by_cases h : i = j
  · subst h; simp only [upd_self]
  · simp only [upd_other _ _ h]

/-- Putting at an index what is there changes nothing. -/
theorem upd_eq_self (s : ∀ i, S i) (i : Fin n) : upd s i (s i) = s := by
  funext j
  by_cases h : i = j
  · subst h; exact upd_self s i _
  · exact upd_other s _ h

end Upd

/-! ### Lists tagged with an index -/

section Tags

/-- Duplicates are removed alike before and after an injective map. -/
theorem eraseDups_map_of_injective {α β : Type} [BEq α] [LawfulBEq α] [BEq β] [LawfulBEq β]
    (f : α → β) (hf : ∀ a b, f a = f b → a = b) :
    ∀ l : List α, (l.map f).eraseDups = l.eraseDups.map f
  | [] => rfl
  | a :: as => by
    have : (as.filter fun b => !b == a).length < as.length + 1 :=
      Nat.lt_add_one_of_le (List.length_filter_le _ as)
    rw [List.map_cons, List.eraseDups_cons, List.eraseDups_cons, List.map_cons, List.filter_map]
    have hp : ((fun b => !b == f a) ∘ f) = fun b => !b == a := by
      funext b
      simp only [Function.comp_def]
      congr 1
      apply Bool.eq_iff_iff.2
      simp only [beq_iff_eq]
      exact ⟨hf b a, congrArg f⟩
    rw [hp, eraseDups_map_of_injective f hf (as.filter fun b => !b == a)]
termination_by l => l.length

variable {n : Nat} {X : Fin n → Type}

/-- Tagging with an index is injective. -/
theorem mk_injective (i : Fin n) : ∀ a b : X i, (⟨i, a⟩ : Σ i, X i) = ⟨i, b⟩ → a = b :=
  fun _ _ h => eq_of_heq (Sigma.mk.inj h).2

/-- A list of a family's values, each tagged with an index, is in no other
    index's block. -/
theorem mk_mem_flatMap_iff (l : List (Fin n)) (f : ∀ i, List (X i)) (i : Fin n) (x : X i) :
    (⟨i, x⟩ : Σ i, X i) ∈ l.flatMap (fun j => (f j).map (Sigma.mk j)) ↔ i ∈ l ∧ x ∈ f i := by
  simp only [List.mem_flatMap, List.mem_map]
  constructor
  · rintro ⟨j, hj, y, hy, h⟩
    obtain ⟨rfl, h2⟩ := Sigma.mk.inj h
    exact ⟨hj, (eq_of_heq h2) ▸ hy⟩
  · rintro ⟨hi, hx⟩
    exact ⟨i, hi, x, hx, rfl⟩

/-- Blocks at distinct indexes, joined, have their duplicates removed block by
    block. -/
theorem eraseDups_flatMap_mk [∀ i, DecidableEq (X i)] :
    ∀ (l : List (Fin n)), l.Nodup → ∀ (f : ∀ i, List (X i)),
      (l.flatMap fun i => (f i).map (Sigma.mk i)).eraseDups =
        l.flatMap fun i => (f i).eraseDups.map (Sigma.mk i)
  | [], _, _ => rfl
  | i :: l, h, f => by
    rw [List.flatMap_cons, List.flatMap_cons, List.eraseDups_append,
      eraseDups_map_of_injective _ (mk_injective i)]
    congr 1
    have hl := (List.nodup_cons.1 h)
    rw [← eraseDups_flatMap_mk l hl.2 f]
    congr 1
    unfold List.removeAll
    apply List.filter_eq_self.2
    rintro ⟨j, y⟩ hy
    have hj := ((mk_mem_flatMap_iff l f j y).1 hy).1
    have hne : j ≠ i := fun e => hl.1 (e ▸ hj)
    simp only [Bool.not_eq_eq_eq_not, Bool.not_true, List.elem_eq_mem, decide_eq_false_iff_not,
      List.mem_map, not_exists, not_and]
    intro z _ hz
    exact hne (Sigma.mk.inj hz).1.symm

/-- Of blocks at distinct indexes, joined, only the block at `i` is not empty:
    the join is that block. -/
theorem flatMap_eq_of_ne {α : Type} (g : Fin n → List α) (i : Fin n)
    (hg : ∀ j, j ≠ i → g j = []) :
    ∀ (l : List (Fin n)), l.Nodup → i ∈ l → l.flatMap g = g i
  | [], _, h => absurd h List.not_mem_nil
  | j :: l, hn, h => by
    rw [List.flatMap_cons]
    by_cases hj : j = i
    · subst hj
      have : l.flatMap g = [] := by
        rw [List.flatMap_eq_nil_iff]
        intro k hk
        exact hg k fun e => (List.nodup_cons.1 hn).1 (e ▸ hk)
      rw [this, List.append_nil]
    · rw [hg j hj, List.nil_append]
      exact flatMap_eq_of_ne g i hg l (List.nodup_cons.1 hn).2
        ((List.mem_cons.1 h).resolve_left fun e => hj e.symm)

/-- Joins of blocks that agree at each index of a list agree. -/
theorem flatMap_congr_mem {α β : Type} {f g : α → List β} :
    ∀ (l : List α), (∀ a ∈ l, f a = g a) → l.flatMap f = l.flatMap g
  | l, h => by rw [List.flatMap_def, List.flatMap_def, List.map_congr_left h]

end Tags

/-! ### What a row's run offers -/

section Offers
variable {n : Nat} {U M : Fin n → Type} [∀ i, DecidableEq (M i)]

/-- What a subscription of part `i` gave, as the row holds it: the
    subscription at `i`, and each message at `i`. -/
def tagGave (i : Fin n) (g : U i × List (M i)) : (Σ i, U i) × List (Σ i, M i) :=
  (⟨i, g.1⟩, g.2.map (Sigma.mk i))

/-- A message of part `i` and its givers, as the row offers them: each at `i`. -/
def tagOffer (i : Fin n) (o : M i × List (U i)) : (Σ i, M i) × List (Σ i, U i) :=
  (⟨i, o.1⟩, o.2.map (Sigma.mk i))

/-- Of the blocks of what the row's subscriptions gave, at distinct indexes,
    those that gave a message at `i` are those of block `i` that gave it. -/
theorem filter_gave (l : List (Fin n)) (hl : l.Nodup) (gave : ∀ i, List (U i × List (M i)))
    (i : Fin n) (hi : i ∈ l) (m : M i) :
    (l.flatMap fun j => (gave j).map (tagGave j)).filter (fun g => g.2.contains ⟨i, m⟩) =
      ((gave i).filter fun g => g.2.contains m).map (tagGave i) := by
  rw [List.filter_flatMap, flatMap_eq_of_ne _ i _ l hl hi]
  · rw [List.filter_map]
    congr 2
    funext g
    simp only [Function.comp_def, tagGave]
    apply Bool.eq_iff_iff.2
    simp only [List.contains_iff_mem, List.mem_map]
    constructor
    · rintro ⟨x, hx, h⟩
      exact (mk_injective i _ _ h) ▸ hx
    · exact fun h => ⟨m, h, rfl⟩
  · intro j hj
    rw [List.filter_eq_nil_iff]
    intro g hg
    simp only [List.mem_map] at hg
    obtain ⟨g', _, rfl⟩ := hg
    simp only [tagGave, List.contains_iff_mem, List.mem_map, not_exists, not_and]
    intro x _ hx
    exact hj (Sigma.mk.inj hx).1

/-- What the row offers, of blocks of what its subscriptions gave at distinct
    indexes, is each block's offers at its index, the blocks in order. -/
theorem offers_flatMap (l : List (Fin n)) (hl : l.Nodup) (gave : ∀ i, List (U i × List (M i))) :
    offers (l.flatMap fun i => (gave i).map (tagGave i)) =
      l.flatMap fun i => (offers (gave i)).map (tagOffer i) := by
  unfold offers
  have h1 : (l.flatMap fun i => (gave i).map (tagGave i)).flatMap (·.2) =
      l.flatMap fun i => ((gave i).flatMap (·.2)).map (Sigma.mk i) := by
    rw [List.flatMap_assoc]
    apply flatMap_congr_mem
    intro i _
    rw [List.flatMap_map, List.map_flatMap]
    rfl
  rw [h1, eraseDups_flatMap_mk l hl, List.map_flatMap]
  apply flatMap_congr_mem
  intro i hi
  rw [List.map_map, List.map_map]
  apply List.map_congr_left
  intro m _
  simp only [Function.comp_def, tagOffer]
  rw [filter_gave l hl gave i hi m, List.map_map, List.map_map]
  rfl

omit [∀ i, DecidableEq (M i)] in
/-- Where no subscription gave a message, nothing is offered. -/
theorem offers_of_none_gave {A B : Type} [DecidableEq B] (gave : List (A × List B))
    (h : ∀ g ∈ gave, g.2 = []) :
    offers gave = [] := by
  unfold offers
  rw [List.flatMap_eq_nil_iff.2 h]
  rfl

end Offers

/-! ### A program's turns -/

section Turns
variable {M C U V : Type} [DecidableEq U]

/-- An output shows what a state shows, and holds what it holds. -/
def Shows (P : Machine M C U V) (o : Output C U V) (t : P.State) : Prop :=
  o.subscriptions = P.subscriptions t ∧ o.view = P.view t

/-- Turns from outputs already given give those, then what the turns give from
    none. -/
theorem foldl_turn_acc (P : Machine M C U V) :
    ∀ (os : List (M × List U)) (t : P.State) (h : List U) (acc : List (Output C U V)),
      os.foldl (turn P) (t, h, acc) =
        ((os.foldl (turn P) (t, h, [])).1, (os.foldl (turn P) (t, h, [])).2.1,
         acc ++ (os.foldl (turn P) (t, h, [])).2.2)
  | [], _, _, acc => by simp
  | (m, g) :: os, t, h, acc => by
    cases hg : g.all (fun u => !h.contains u)
    · simp only [List.foldl, turn_call P t h _ m g hg]
      rw [foldl_turn_acc P os _ _ (acc ++ _), foldl_turn_acc P os _ _ ([] ++ _)]
      simp
    · simp only [List.foldl, turn_skip P t h _ m g hg]
      exact foldl_turn_acc P os t h acc

/-- Turns from a state, holding what it holds, leave a state holding what it
    holds; and the last output given, or `d` if none is, shows what that state
    shows. -/
theorem foldl_turn_shows (P : Machine M C U V) :
    ∀ (os : List (M × List U)) (t : P.State) (acc : List (Output C U V)) (d : Output C U V),
      Shows P (acc.getLast?.getD d) t →
      (os.foldl (turn P) (t, P.subscriptions t, acc)).2.1 =
          P.subscriptions (os.foldl (turn P) (t, P.subscriptions t, acc)).1 ∧
        Shows P ((os.foldl (turn P) (t, P.subscriptions t, acc)).2.2.getLast?.getD d)
          (os.foldl (turn P) (t, P.subscriptions t, acc)).1
  | [], _, _, _, h => ⟨rfl, h⟩
  | (m, g) :: os, t, acc, d, h => by
    cases hg : g.all (fun u => !(P.subscriptions t).contains u)
    · simp only [List.foldl, turn_call P t _ acc m g hg]
      exact foldl_turn_shows P os _ _ d (by simp [Shows, Machine.step])
    · simp only [List.foldl, turn_skip P t _ acc m g hg]
      exact foldl_turn_shows P os t acc d h

end Turns

/-! ### A row's turns over one part's messages -/

section Row
variable {n : Nat} {σ : Fin n → Sig}

/-- What each part's state shows and holds, having caused nothing. -/
def shownRow (p : ∀ i, Part (σ i)) (s : ∀ i, (p i).State) : ∀ j, PartOutput (σ j) :=
  fun j => (p j).shown (s j)

/-- A row holds a subscription at `i` exactly when part `i` holds it. -/
theorem mem_row_subscriptions (p : ∀ i, Part (σ i)) (s : (row σ p).State) (i : Fin n)
    (v : (σ i).U) :
    (⟨i, v⟩ : Σ i, (σ i).U) ∈ (row σ p).subscriptions s ↔ v ∈ (p i).subscriptions (s i) := by
  simp only [row]
  rw [mk_mem_flatMap_iff]
  exact ⟨fun h => h.2, fun h => ⟨List.mem_finRange i, h⟩⟩

/-- An output given beside the others' latest holds a subscription at `j`
    exactly when the latest output at `j` holds it. -/
theorem mem_beside_subscriptions (i : Fin n) (L : ∀ j, PartOutput (σ j)) (j : Fin n)
    (v : (σ j).U) :
    (⟨j, v⟩ : Σ i, (σ i).U) ∈ (beside σ i L).subscriptions ↔ v ∈ (L j).subscriptions := by
  simp only [beside]
  rw [mk_mem_flatMap_iff]
  exact ⟨fun h => h.2, fun h => ⟨List.mem_finRange j, h⟩⟩

/-- Two rows of outputs that show and hold alike, and of which the outputs at
    `i` caused alike, give alike beside each other at `i`. -/
theorem beside_congr (i : Fin n) (L L' : ∀ j, PartOutput (σ j))
    (hc : (L i).caused = (L' i).caused)
    (hs : ∀ j, (L j).subscriptions = (L' j).subscriptions ∧ (L j).view = (L' j).view) :
    beside σ i L = beside σ i L' := by
  simp only [beside, hc]
  congr 1
  · apply flatMap_congr_mem
    intro j _
    rw [(hs j).1]
  · funext j
    exact (hs j).2

/-- Each output of a row of states, with one replaced, shows what the state
    there shows, given that the replacement does. -/
theorem shows_upd (p : ∀ i, Part (σ i)) (s : ∀ i, (p i).State) (L : ∀ j, PartOutput (σ j))
    (hL : ∀ j, j ≠ i → Shows (p j) (L j) (s j)) (o : PartOutput (σ i)) (t : (p i).State)
    (ho : Shows (p i) o t) : ∀ j, Shows (p j) (upd L i o j) (upd s i t j) := by
  intro j
  by_cases h : i = j
  · subst h
    rw [upd_self, upd_self]
    exact ho
  · rw [upd_other _ _ h, upd_other _ _ h]
    exact hL j fun e => h e.symm

/-- A call of a row at a message at `i` is a call of part `i`: its state is put
    at `i`, and its output is given beside what the other parts show. -/
theorem row_step (p : ∀ i, Part (σ i)) (s : ∀ i, (p i).State) (i : Fin n) (m : (σ i).M) :
    (row σ p).step s ⟨i, m⟩ =
      (upd s i ((p i).step (s i) m).1,
       beside σ i (upd (shownRow p s) i ((p i).step (s i) m).2)) := by
  refine Prod.ext rfl ?_
  have hs := shows_upd p s (shownRow p s) (fun j _ => ⟨rfl, rfl⟩) ((p i).step (s i) m).2
    ((p i).step (s i) m).1 ⟨rfl, rfl⟩
  simp only [Machine.step] at hs
  simp only [Machine.step, row, beside, upd_self]
  congr 1
  · apply flatMap_congr_mem
    intro j _
    rw [(hs j).1]
  · funext j
    rw [(hs j).2]

/-- What the parts show, with one state replaced, and then an output put at its
    index, is what they show with that output put there. -/
theorem upd_shownRow_upd (p : ∀ i, Part (σ i)) (s : ∀ i, (p i).State) (i : Fin n)
    (t : (p i).State) (o : PartOutput (σ i)) :
    upd (shownRow p (upd s i t)) i o = upd (shownRow p s) i o := by
  funext j
  by_cases h : i = j
  · subst h
    rw [upd_self, upd_self]
  · rw [upd_other _ _ h, upd_other _ _ h]
    simp only [shownRow]
    rw [upd_other _ _ h]

/-- Outputs given in turn beside the others' latest: each is given beside them,
    and the last is left the latest at `i`. -/
theorem foldl_givenBeside (i : Fin n) :
    ∀ (outs : List (PartOutput (σ i))) (L : ∀ j, PartOutput (σ j)) (acc : List (RowOutput σ)),
      outs.foldl (fun acc o => (upd acc.1 i o, acc.2 ++ [beside σ i (upd acc.1 i o)])) (L, acc) =
        (upd L i (outs.getLast?.getD (L i)), acc ++ outs.map fun o => beside σ i (upd L i o))
  | [], L, acc => by simp [upd_eq_self]
  | o :: outs, L, acc => by
    rw [List.foldl_cons, foldl_givenBeside i outs, upd_upd, upd_self, List.getLast?_cons,
      Option.getD_some, List.map_cons, List.append_assoc, List.singleton_append]
    simp only [upd_upd]

/-- Part `i`'s outputs given beside the others' latest: each is given beside
    them, and the last is left the latest at `i`. -/
theorem givenBeside_eq (i : Fin n) (outs : List (PartOutput (σ i))) (L : ∀ j, PartOutput (σ j)) :
    givenBeside σ i outs L =
      (upd L i (outs.getLast?.getD (L i)), outs.map fun o => beside σ i (upd L i o)) := by
  unfold givenBeside
  rw [foldl_givenBeside, List.nil_append]

variable [∀ i, DecidableEq (σ i).U]

/-- The row skips a message at `i` exactly when part `i` would skip it. -/
theorem all_not_held (p : ∀ i, Part (σ i)) (s : ∀ i, (p i).State) (i : Fin n)
    (g : List (σ i).U) :
    (g.map (Sigma.mk i)).all (fun u => !((row σ p).subscriptions s).contains u) =
      g.all (fun u => !((p i).subscriptions (s i)).contains u) := by
  rw [List.all_map]
  congr 1
  funext v
  simp only [Function.comp_def]
  congr 1
  apply Bool.eq_iff_iff.2
  rw [List.contains_iff_mem, List.contains_iff_mem]
  exact mem_row_subscriptions p s i v

/-- The row's turns over messages at `i` are part `i`'s turns over them: part
    `i`'s state is put at `i`, and each output is given beside what the other
    parts show. -/
theorem foldl_turn_row (p : ∀ i, Part (σ i)) (i : Fin n) :
    ∀ (os : List ((σ i).M × List (σ i).U)) (s : ∀ i, (p i).State) (acc : List (RowOutput σ)),
      (os.map (tagOffer (U := fun j => (σ j).U) (M := fun j => (σ j).M) i)).foldl
          (turn (row σ p)) (s, (row σ p).subscriptions s, acc) =
        (upd s i (os.foldl (turn (p i)) (s i, (p i).subscriptions (s i), [])).1,
         (row σ p).subscriptions
           (upd s i (os.foldl (turn (p i)) (s i, (p i).subscriptions (s i), [])).1),
         acc ++ (os.foldl (turn (p i)) (s i, (p i).subscriptions (s i), [])).2.2.map
           fun o => beside σ i (upd (shownRow p s) i o))
  | [], s, acc => by
    simp only [List.map_nil, List.foldl_nil, upd_eq_self, List.append_nil]
    rfl
  | (m, g) :: os, s, acc => by
    cases hg : g.all (fun u => !((p i).subscriptions (s i)).contains u)
    · have hrow : (g.map (Sigma.mk i)).all
          (fun u => !((row σ p).subscriptions s).contains u) = false := by
        rw [all_not_held]; exact hg
      have h1 : turn (row σ p) (s, (row σ p).subscriptions s, acc) (tagOffer i (m, g)) =
          (upd s i ((p i).step (s i) m).1,
           (row σ p).subscriptions (upd s i ((p i).step (s i) m).1),
           acc ++ [beside σ i (upd (shownRow p s) i ((p i).step (s i) m).2)]) := by
        rw [tagOffer, turn_call (row σ p) s _ acc ⟨i, m⟩ _ hrow]
        refine Prod.ext rfl (Prod.ext rfl ?_)
        rw [row_step]
      rw [List.map_cons, List.foldl_cons, h1]
      refine (foldl_turn_row p i os _ _).trans ?_
      rw [List.foldl_cons, turn_call (p i) (s i) _ [] m g hg, List.nil_append,
        foldl_turn_acc (p i) os _ _ [_]]
      simp only [upd_self, upd_upd, upd_shownRow_upd, Machine.step, List.map_cons,
        List.append_assoc, List.singleton_append]
      rfl
    · have hrow : (g.map (Sigma.mk i)).all
          (fun u => !((row σ p).subscriptions s).contains u) = true := by
        rw [all_not_held]; exact hg
      rw [List.map_cons, List.foldl_cons, tagOffer, turn_skip (row σ p) s _ acc ⟨i, m⟩ _ hrow,
        List.foldl_cons, turn_skip (p i) (s i) _ [] m g hg]
      exact foldl_turn_row p i os s acc

end Row

/-! ### A run's step -/

section RunStep
variable {M C U V E S : Type} [DecidableEq U] [DecidableEq M] [Subscription U E M S]
open Subscription

/-- What the subscriptions a run holds give at an event, each with its
    messages: rule 2, as `Run` computes it. -/
def gaveAt (K : Held U (E := E) (M := M) (S := S)) (e : E) : List (U × List M) :=
  K.subscriptions.eraseDups.map fun u => (u, ((machine u).step e (K.reached u)).1)

/-- At an event, a run gives what its turns over what is offered give, is left
    at the state they leave, and holds what they leave held. -/
theorem Run_step (P : Machine M C U V) (e : E) (y : (Run (E := E) P).State) :
    ((Run P).step e y).1 =
        ((offers (gaveAt y.2 e)).foldl (turn P) (y.1, y.2.subscriptions, [])).2.2 ∧
      ((Run P).step e y).2.1 =
        ((offers (gaveAt y.2 e)).foldl (turn P) (y.1, y.2.subscriptions, [])).1 ∧
      ((Run P).step e y).2.2.subscriptions =
        ((offers (gaveAt y.2 e)).foldl (turn P) (y.1, y.2.subscriptions, [])).2.1 :=
  ⟨rfl, rfl, rfl⟩

/-- After an event, the machine of a subscription a run holds is its machine
    stepped at the event if it was held before the event and by each output
    the event gave, else its first state. Rule 5. -/
theorem Run_step_reached (P : Machine M C U V) (e : E) (y : (Run (E := E) P).State) (u : U) :
    ((Run P).step e y).2.2.reached u =
      if u ∈ ((Run P).step e y).2.2.subscriptions then
        (if u ∈ y.2.subscriptions ∧ ∀ o ∈ ((Run P).step e y).1, u ∈ o.subscriptions then
           ((machine u).step e (y.2.reached u)).2
         else (machine u).init)
      else y.2.reached u := rfl

end RunStep

/-! ### A subscription in its place -/

section InPlace
variable {n : Nat} {E S : Type} [Places E] {U M : Fin n → Type}
  [∀ i, Subscription (U i) E (M i) S]
open Subscription

/-- At an event at another index, a row's subscription at `i` gives nothing. -/
theorem inPlace_fst_none (i : Fin n) (v : U i) {e : E} (h : Places.un i.val e = none)
    (x : (machine (E := E) (M := Σ i, M i) (S := S) (⟨i, v⟩ : Σ i, U i)).State) :
    ((machine (E := E) (M := Σ i, M i) (S := S) (⟨i, v⟩ : Σ i, U i)).step e x).1 = [] := by
  simp [machine, placing, Mealy.Machine.seq, Mealy.Machine.arr, Mealy.Machine.opt, h]

/-- At an event at another index, the machine of a row's subscription at `i`
    stays where it is. -/
theorem inPlace_state_none (i : Fin n) (v : U i) {e : E} (h : Places.un i.val e = none)
    (x : (machine (E := E) (M := Σ i, M i) (S := S) (⟨i, v⟩ : Σ i, U i)).State) :
    ((machine (E := E) (M := Σ i, M i) (S := S) (⟨i, v⟩ : Σ i, U i)).step e x).2.1.2 =
      x.1.2 := by
  simp [machine, placing, Mealy.Machine.seq, Mealy.Machine.arr, Mealy.Machine.opt, h]

/-- At an event placing `e'` at `i`, or `e'` in no place, a row's subscription
    at `i` gives what part `i`'s subscription gives at `e'`, at `i`. -/
theorem inPlace_fst_some (i : Fin n) (v : U i) {e e' : E} (h : Places.un i.val e = some e')
    (x : (machine (E := E) (M := Σ i, M i) (S := S) (⟨i, v⟩ : Σ i, U i)).State) :
    ((machine (E := E) (M := Σ i, M i) (S := S) (⟨i, v⟩ : Σ i, U i)).step e x).1 =
      ((machine (E := E) (M := M i) (S := S) v).step e' x.1.2).1.map (Sigma.mk i) := by
  simp [machine, placing, Mealy.Machine.seq, Mealy.Machine.arr, Mealy.Machine.opt, h]

/-- At an event placing `e'` at `i`, or `e'` in no place, the machine of a
    row's subscription at `i` goes where part `i`'s goes at `e'`. -/
theorem inPlace_state_some (i : Fin n) (v : U i) {e e' : E} (h : Places.un i.val e = some e')
    (x : (machine (E := E) (M := Σ i, M i) (S := S) (⟨i, v⟩ : Σ i, U i)).State) :
    ((machine (E := E) (M := Σ i, M i) (S := S) (⟨i, v⟩ : Σ i, U i)).step e x).2.1.2 =
      ((machine (E := E) (M := M i) (S := S) v).step e' x.1.2).2 := by
  simp [machine, placing, Mealy.Machine.seq, Mealy.Machine.arr, Mealy.Machine.opt, h]

end InPlace

/-! ### The row's run beside its parts' runs -/

section RowRun
variable {n : Nat} {E S : Type} [Places E] {σ : Fin n → Sig}
  [∀ i, DecidableEq (σ i).U] [∀ i, DecidableEq (σ i).M]
  [∀ i, Subscription (σ i).U E (σ i).M S]

/-- A state of the row's run beside a state of its parts' runs: the row's state
    at `j` is part `j`'s run's; the row holds what its parts hold; what a
    subscription at `j` has reached is what part `j`'s run's has; and each
    part's latest shows what its state shows. -/
structure Related (p : ∀ i, Part (σ i)) (x : (Run (E := E) (S := S) (row σ p)).State)
    (st : Beside σ p (E := E) (S := S)) : Prop where
  state : ∀ j, (st.runs j).1 = x.1 j
  held : x.2.subscriptions = (row σ p).subscriptions x.1
  runHeld : ∀ j, (st.runs j).2.subscriptions = (p j).subscriptions (x.1 j)
  reached : ∀ j (v : (σ j).U), v ∈ (p j).subscriptions (x.1 j) →
    (x.2.reached ⟨j, v⟩).1.2 = (st.runs j).2.reached v
  latest : ∀ j, Shows (p j) (st.latest j) (x.1 j)

/-- Part way through an event, what the row's turns have reached beside what
    the parts' shares have: the row's state at `j` is part `j`'s run's; the
    row holds what its state holds; both have given the same; each part's run
    holds what its state holds; and each part's latest shows what its state
    shows. -/
structure Inv (p : ∀ i, Part (σ i))
    (r : (row σ p).State × List (Σ i, (σ i).U) × List (RowOutput σ))
    (b : Beside σ p (E := E) (S := S) × List (RowOutput σ)) : Prop where
  state : ∀ j, (b.1.runs j).1 = r.1 j
  held : r.2.1 = (row σ p).subscriptions r.1
  outs : r.2.2 = b.2
  runHeld : ∀ j, (b.1.runs j).2.subscriptions = (p j).subscriptions (r.1 j)
  latest : ∀ j, Shows (p j) (b.1.latest j) (r.1 j)

/-- What part `j`'s run offers at an event: what its subscriptions give at the
    event placed at `j`, or nothing if the event is at another index. -/
def partOffers (p : ∀ i, Part (σ i)) (e : E) (st : Beside σ p (E := E) (S := S)) (j : Fin n) :
    List ((σ j).M × List (σ j).U) :=
  match Places.un j.val e with
  | none => []
  | some e' => offers (gaveAt (st.runs j).2 e')

/-- Part `j`'s run after its share of an event: stepped at the event placed at
    `j`, or as it was if the event is at another index. -/
def steppedRun (p : ∀ i, Part (σ i)) (e : E) (st : Beside σ p (E := E) (S := S)) (j : Fin n) :
    (Run (E := E) (S := S) (p j)).State :=
  match Places.un j.val e with
  | none => st.runs j
  | some e' => ((Run (p j)).step e' (st.runs j)).2

/-- What the row's run offers at an event is what each part's run offers, at
    its index, the parts in order. -/
theorem offers_row (p : ∀ i, Part (σ i)) (e : E) (x : (Run (E := E) (S := S) (row σ p)).State)
    (st : Beside σ p) (hR : Related p x st) :
    offers (gaveAt x.2 e) =
      (List.finRange n).flatMap fun j =>
        (partOffers p e st j).map (tagOffer (U := fun j => (σ j).U) (M := fun j => (σ j).M) j) := by
  let G : ∀ j, List ((σ j).U × List (σ j).M) := fun j =>
    match Places.un j.val e with
    | none => ((p j).subscriptions (x.1 j)).eraseDups.map fun v => (v, [])
    | some e' => gaveAt (st.runs j).2 e'
  have hgave : gaveAt x.2 e =
      (List.finRange n).flatMap fun j =>
        (G j).map (tagGave (U := fun j => (σ j).U) (M := fun j => (σ j).M) j) := by
    unfold gaveAt
    rw [hR.held]
    simp only [row]
    rw [eraseDups_flatMap_mk _ (List.nodup_finRange n), List.map_flatMap]
    apply flatMap_congr_mem
    intro j _
    rw [List.map_map]
    simp only [G]
    cases hu : Places.un j.val e with
    | none =>
      rw [List.map_map]
      apply List.map_congr_left
      intro v _
      simp only [Function.comp_def, tagGave, List.map_nil]
      exact Prod.ext rfl
        (inPlace_fst_none (U := fun j => (σ j).U) (M := fun j => (σ j).M) j v hu _)
    | some e' =>
      unfold gaveAt
      rw [hR.runHeld j, List.map_map]
      apply List.map_congr_left
      intro v hv
      simp only [Function.comp_def, tagGave]
      refine Prod.ext rfl ((inPlace_fst_some (U := fun j => (σ j).U) (M := fun j => (σ j).M)
        j v hu _).trans ?_)
      rw [hR.reached j v (List.mem_eraseDups.1 hv)]
  rw [hgave, offers_flatMap _ (List.nodup_finRange n)]
  apply flatMap_congr_mem
  intro j _
  simp only [G, partOffers]
  cases hu : Places.un j.val e with
  | none =>
    simp only
    rw [offers_of_none_gave]
    intro g hg
    simp only [List.mem_map] at hg
    obtain ⟨_, _, rfl⟩ := hg
    rfl
  | some e' => rfl

/-- One part's share of an event keeps `Inv` beside the row's turns over that
    part's offers, and leaves that part's run stepped. -/
theorem share_inv (p : ∀ i, Part (σ i)) (e : E) (st : Beside σ p (E := E) (S := S)) (j : Fin n)
    (r : (row σ p).State × List (Σ i, (σ i).U) × List (RowOutput σ))
    (b : Beside σ p (E := E) (S := S) × List (RowOutput σ))
    (hinv : Inv p r b) (hj : b.1.runs j = st.runs j) :
    Inv p (((partOffers p e st j).map
        (tagOffer (U := fun j => (σ j).U) (M := fun j => (σ j).M) j)).foldl (turn (row σ p)) r)
      (shareOf σ p e b j) ∧
    (shareOf σ p e b j).1.runs = upd b.1.runs j (steppedRun p e st j) := by
  obtain ⟨s, h, acc⟩ := r
  obtain ⟨hstate, hheld, houts, hrunHeld, hlatest⟩ := hinv
  simp only at hheld hstate houts hrunHeld hlatest
  subst hheld
  unfold partOffers steppedRun shareOf
  cases hu : Places.un j.val e with
  | none =>
    refine ⟨⟨hstate, rfl, houts, hrunHeld, hlatest⟩, ?_⟩
    simp only
    rw [← hj, upd_eq_self]
  | some e' =>
    simp only
    have hstep := Run_step (p j) e' (b.1.runs j)
    rw [hstate j, hrunHeld j, hj] at hstep
    rw [hj]
    generalize hY : (Run (p j)).step e' (st.runs j) = Y at hstep ⊢
    generalize hos : offers (gaveAt (st.runs j).2 e') = os at hstep ⊢
    generalize hR : os.foldl (turn (p j)) (s j, (p j).subscriptions (s j), []) = R at hstep
    obtain ⟨hY1, hY21, hY22⟩ := hstep
    have hshows := foldl_turn_shows (p j) os (s j) [] (b.1.latest j) (hlatest j)
    rw [hR] at hshows
    suffices H : ∀ r', r' = (upd s j R.1, (row σ p).subscriptions (upd s j R.1),
        acc ++ R.2.2.map fun o => beside σ j (upd (shownRow p s) j o)) →
        Inv p r' (⟨upd b.1.runs j Y.2, (givenBeside σ j Y.1 b.1.latest).1⟩,
          b.2 ++ (givenBeside σ j Y.1 b.1.latest).2) by
      refine ⟨H _ ?_, rfl⟩
      rw [← hR]
      exact foldl_turn_row p j os s acc
    rintro r' rfl
    rw [givenBeside_eq, hY1]
    refine ⟨fun k => ?_, rfl, ?_, fun k => ?_, ?_⟩
    · by_cases hk : j = k
      · subst hk
        simp only [upd_self]
        exact hY21.trans (upd_self (S := fun k => (p k).State) s j R.1).symm
      · simp only [upd_other _ _ hk]
        exact (hstate k).trans (upd_other (S := fun k => (p k).State) s R.1 hk).symm
    · simp only
      rw [houts]
      congr 1
      apply List.map_congr_left
      intro o _
      apply beside_congr
      · simp only [upd_self]
      · intro k
        by_cases hk : j = k
        · subst hk
          simp [upd_self]
        · simp only [upd_other _ _ hk, shownRow, Machine.shown]
          exact ⟨(hlatest k).1.symm, (hlatest k).2.symm⟩
    · by_cases hk : j = k
      · subst hk
        simp only [upd_self]
        rw [hY22]
        exact hshows.1.trans (congrArg (p j).subscriptions
          (upd_self (S := fun k => (p k).State) s j R.1).symm)
      · simp only [upd_other _ _ hk]
        exact (hrunHeld k).trans (congrArg (p k).subscriptions
          (upd_other (S := fun k => (p k).State) s R.1 hk).symm)
    · exact shows_upd p s b.1.latest (fun k _ => hlatest k) _ R.1 hshows.2

/-- The parts' shares of an event, in the order of distinct indexes, keep `Inv`
    beside the row's turns over their offers; and leave the run of each part
    shared stepped, and of each other part as it was. -/
theorem fold_inv (p : ∀ i, Part (σ i)) (e : E) (st : Beside σ p (E := E) (S := S)) :
    ∀ (l : List (Fin n)), l.Nodup →
      ∀ (r : (row σ p).State × List (Σ i, (σ i).U) × List (RowOutput σ))
        (b : Beside σ p (E := E) (S := S) × List (RowOutput σ)),
        Inv p r b → (∀ j ∈ l, b.1.runs j = st.runs j) →
        Inv p (l.foldl (fun acc j => ((partOffers p e st j).map
            (tagOffer (U := fun j => (σ j).U) (M := fun j => (σ j).M) j)).foldl
              (turn (row σ p)) acc) r)
          (l.foldl (shareOf σ p e) b) ∧
        (∀ j ∈ l, (l.foldl (shareOf σ p e) b).1.runs j = steppedRun p e st j) ∧
        (∀ j, j ∉ l → (l.foldl (shareOf σ p e) b).1.runs j = b.1.runs j)
  | [], _, _, _, hinv, _ => ⟨hinv, fun _ h => absurd h List.not_mem_nil, fun _ _ => rfl⟩
  | i :: l, hn, r, b, hinv, hl => by
    have hn' := List.nodup_cons.1 hn
    obtain ⟨hinv1, hruns1⟩ := share_inv p e st i r b hinv (hl i List.mem_cons_self)
    have hl1 : ∀ j ∈ l, (shareOf σ p e b i).1.runs j = st.runs j := by
      intro j hj
      have hij : i ≠ j := fun h => hn'.1 (h ▸ hj)
      rw [hruns1, upd_other _ _ hij]
      exact hl j (List.mem_cons_of_mem i hj)
    obtain ⟨hinv2, hin, hout⟩ := fold_inv p e st l hn'.2 _ _ hinv1 hl1
    refine ⟨hinv2, fun j hj => ?_, fun j hj => ?_⟩
    · by_cases hjl : j ∈ l
      · exact hin j hjl
      · have hji : i = j := ((List.mem_cons.1 hj).resolve_right hjl).symm
        subst hji
        simp only [List.foldl_cons]
        rw [hout i hjl, hruns1, upd_self]
    · have hjl : j ∉ l := fun h => hj (List.mem_cons_of_mem i h)
      have hij : i ≠ j := fun h => hj (h ▸ List.mem_cons_self)
      simp only [List.foldl_cons]
      rw [hout j hjl, hruns1, upd_other _ _ hij]

/-- What part `j`'s run gives at an event: its outputs at the event placed at
    `j`, or none if the event is at another index. -/
def partOutputs (p : ∀ i, Part (σ i)) (e : E) (st : Beside σ p (E := E) (S := S)) (j : Fin n) :
    List (PartOutput (σ j)) :=
  match Places.un j.val e with
  | none => []
  | some e' => ((Run (p j)).step e' (st.runs j)).1

/-- One part's share of an event gives what was given before, then each of
    that part's outputs beside the others' latest. -/
theorem shareOf_outputs (p : ∀ i, Part (σ i)) (e : E) (st : Beside σ p (E := E) (S := S))
    (b : Beside σ p (E := E) (S := S) × List (RowOutput σ)) (j : Fin n)
    (hj : b.1.runs j = st.runs j) :
    (shareOf σ p e b j).2 =
      b.2 ++ (partOutputs p e st j).map fun o => beside σ j (upd b.1.latest j o) := by
  unfold shareOf partOutputs
  cases Places.un j.val e with
  | none => simp
  | some e' =>
    simp only
    rw [givenBeside_eq, hj]

/-- The parts' shares of an event, in the order of distinct indexes: given a
    subscription that part `j` holds before them and after, each output they
    give holds it at `j` exactly when each output given before them did, and,
    if part `j` shared, each output of part `j`'s run holds it. -/
theorem fold_thru (p : ∀ i, Part (σ i)) (e : E) (st : Beside σ p (E := E) (S := S)) :
    ∀ (l : List (Fin n)), l.Nodup →
      ∀ (r : (row σ p).State × List (Σ i, (σ i).U) × List (RowOutput σ))
        (b : Beside σ p (E := E) (S := S) × List (RowOutput σ)),
        Inv p r b → (∀ j ∈ l, b.1.runs j = st.runs j) →
        ∀ (j : Fin n) (v : (σ j).U),
          v ∈ (p j).subscriptions (b.1.runs j).1 →
          v ∈ (p j).subscriptions ((l.foldl (shareOf σ p e) b).1.runs j).1 →
          ((∀ o ∈ (l.foldl (shareOf σ p e) b).2, (⟨j, v⟩ : Σ i, (σ i).U) ∈ o.subscriptions) ↔
            (∀ o ∈ b.2, (⟨j, v⟩ : Σ i, (σ i).U) ∈ o.subscriptions) ∧
              (j ∈ l → ∀ o ∈ partOutputs p e st j, v ∈ o.subscriptions))
  | [], _, _, _, _, _, _, _, _, _ => by simp
  | i :: l, hn, r, b, hinv, hl, j, v, hv0, hv1 => by
    have hn' := List.nodup_cons.1 hn
    obtain ⟨hinv1, hruns1⟩ := share_inv p e st i r b hinv (hl i List.mem_cons_self)
    have hl1 : ∀ k ∈ l, (shareOf σ p e b i).1.runs k = st.runs k := by
      intro k hk
      have hik : i ≠ k := fun h => hn'.1 (h ▸ hk)
      rw [hruns1, upd_other _ _ hik]
      exact hl k (List.mem_cons_of_mem i hk)
    obtain ⟨-, -, hout⟩ := fold_inv p e st l hn'.2 _ _ hinv1 hl1
    simp only [List.foldl_cons] at hv1 ⊢
    by_cases hij : i = j
    · subst hij
      have hvmid : v ∈ (p i).subscriptions ((shareOf σ p e b i).1.runs i).1 := by
        rw [← hout i hn'.1]; exact hv1
      rw [fold_thru p e st l hn'.2 _ _ hinv1 hl1 i v hvmid hv1,
        shareOf_outputs p e st b i (hl i List.mem_cons_self), List.forall_mem_append,
        List.forall_mem_map]
      simp only [mem_beside_subscriptions, upd_self, List.mem_cons_self, true_implies,
        hn'.1, false_implies, and_true]
    · have hvmid : v ∈ (p j).subscriptions ((shareOf σ p e b i).1.runs j).1 := by
        rw [hruns1, upd_other _ _ hij]; exact hv0
      rw [fold_thru p e st l hn'.2 _ _ hinv1 hl1 j v hvmid hv1,
        shareOf_outputs p e st b i (hl i List.mem_cons_self), List.forall_mem_append,
        List.forall_mem_map]
      have hblock : ∀ o ∈ partOutputs p e st i,
          (⟨j, v⟩ : Σ i, (σ i).U) ∈ (beside σ i (upd b.1.latest i o)).subscriptions := by
        intro o _
        rw [mem_beside_subscriptions, upd_other _ _ hij, (hinv.latest j).1, ← hinv.state j]
        exact hv0
      have hjl : j ∈ i :: l ↔ j ∈ l :=
        ⟨fun h => (List.mem_cons.1 h).resolve_left fun e => hij e.symm, List.mem_cons_of_mem i⟩
      rw [hjl]
      exact ⟨fun h => ⟨h.1.1, h.2⟩, fun h => ⟨⟨h.1, hblock⟩, h.2⟩⟩

end RowRun

end Tea.RowRun

namespace Tea
open RowRun

variable {n : Nat} {E S : Type} [Places E] (σ : Fin n → Sig)
  [∀ i, DecidableEq (σ i).U] [∀ i, DecidableEq (σ i).M]
  [∀ i, Subscription (σ i).U E (σ i).M S]

/-- **The run of a row is its parts' runs, side by side.** PAR_RUN. -/
theorem Run_row (p : ∀ i, Part (σ i)) :
    (Run (row σ p) : Mealy.Machine E _) ≈ sideBySide σ p := by
  refine Mealy.Machine.Bisim.sound ⟨fun x st => Related p x st, ?_, ?_⟩
  · exact ⟨fun _ => rfl, rfl, fun _ => rfl, fun _ _ _ => rfl, fun _ => ⟨rfl, rfl⟩⟩
  intro x st hR e
  have hinv0 : Inv p (x.1, x.2.subscriptions, []) (st, []) :=
    ⟨hR.state, hR.held, rfl, hR.runHeld, hR.latest⟩
  obtain ⟨hI, hin, -⟩ := fold_inv p e st (List.finRange n) (List.nodup_finRange n) _ _ hinv0
    (fun _ _ => rfl)
  obtain ⟨hs, hh, ho, hrh, hl⟩ := hI
  obtain ⟨h1, h2, h3⟩ := Run_step (row σ p) e x
  rw [offers_row p e x st hR, List.foldl_flatMap] at h1 h2 h3
  refine ⟨h1.trans ho, ⟨fun j => ?_, ?_, fun j => ?_, fun j v hv => ?_, fun j => ?_⟩⟩
  · rw [h2]; exact hs j
  · rw [h3, h2]; exact hh
  · rw [h2]; exact hrh j
  · rw [h2] at hv
    have hmem : (⟨j, v⟩ : Σ i, (σ i).U) ∈ ((Run (row σ p)).step e x).2.2.subscriptions := by
      rw [h3, hh]
      exact (mem_row_subscriptions p _ j v).2 hv
    have hmem0 : (⟨j, v⟩ : Σ i, (σ i).U) ∈ x.2.subscriptions ↔
        v ∈ (p j).subscriptions (x.1 j) := by
      rw [hR.held]
      exact mem_row_subscriptions p _ j v
    have hthru : v ∈ (p j).subscriptions (x.1 j) →
        ((∀ o ∈ ((Run (row σ p)).step e x).1, (⟨j, v⟩ : Σ i, (σ i).U) ∈ o.subscriptions) ↔
          ∀ o ∈ partOutputs p e st j, v ∈ o.subscriptions) := by
      intro hv0
      rw [h1.trans ho, fold_thru p e st (List.finRange n) (List.nodup_finRange n) _ _ hinv0
        (fun _ _ => rfl) j v (by rw [hR.state j]; exact hv0) (by rw [hs j]; exact hv)]
      simp only [List.not_mem_nil, false_implies, implies_true, List.mem_finRange, true_implies,
        true_and]
    have hrun := hin j (List.mem_finRange j)
    have hsj := hs j
    have hrhj := hrh j
    show (((Run (row σ p)).step e x).2.2.reached ⟨j, v⟩).1.2 =
      (((List.finRange n).foldl (shareOf σ p e) (st, [])).1.runs j).2.reached v
    rw [Run_step_reached, ite_eq_left hmem, hrun]
    rw [hrun] at hsj hrhj
    unfold steppedRun at hsj hrhj ⊢
    cases hu : Places.un j.val e with
    | none =>
      simp only [hu] at hsj hrhj ⊢
      have hv0 : v ∈ (p j).subscriptions (x.1 j) := by
        rw [← hR.state j, hsj]; exact hv
      have hnone : ∀ o ∈ partOutputs p e st j, v ∈ o.subscriptions := by
        simp only [partOutputs, hu, List.not_mem_nil, false_implies, implies_true]
      rw [ite_eq_left ⟨hmem0.2 hv0, (hthru hv0).2 hnone⟩,
        inPlace_state_none (U := fun j => (σ j).U) (M := fun j => (σ j).M) j v hu]
      exact hR.reached j v hv0
    | some e' =>
      simp only [hu] at hsj hrhj ⊢
      have hvj : v ∈ ((Run (p j)).step e' (st.runs j)).2.2.subscriptions := hrhj ▸ hv
      rw [Run_step_reached (p j) e' (st.runs j) v, ite_eq_left hvj]
      by_cases hv0 : v ∈ (p j).subscriptions (x.1 j)
      · have hvst : v ∈ (st.runs j).2.subscriptions := (hR.runHeld j).symm ▸ hv0
        have hpart : partOutputs p e st j = ((Run (p j)).step e' (st.runs j)).1 := by
          simp only [partOutputs, hu]
        rw [hpart] at hthru
        by_cases hc : ∀ o ∈ ((Run (p j)).step e' (st.runs j)).1, v ∈ o.subscriptions
        · rw [ite_eq_left ⟨hmem0.2 hv0, (hthru hv0).2 hc⟩, ite_eq_left ⟨hvst, hc⟩,
            inPlace_state_some (U := fun j => (σ j).U) (M := fun j => (σ j).M) j v hu,
            hR.reached j v hv0]
        · rw [ite_eq_right (fun h => hc ((hthru hv0).1 h.2)), ite_eq_right (fun h => hc h.2)]
          rfl
      · have hvst : v ∉ (st.runs j).2.subscriptions := fun h => hv0 ((hR.runHeld j) ▸ h)
        rw [ite_eq_right (fun h => hv0 (hmem0.1 h.1)), ite_eq_right (fun h => hvst h.1)]
        rfl
  · rw [h2]; exact hl j

end Tea
