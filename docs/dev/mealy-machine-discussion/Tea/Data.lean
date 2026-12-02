namespace Tea

/-! ## Data

The spec's `Data` (`/spec/README.md`, "Data"): `null`, booleans, integers,
strings, lists and objects, with no float. An object keeps its keys sorted and
unique, so two data the spec calls equal are equal in Lean, whatever order
their keys were given in. -/

/-- A JSON value without floats, an object's entries in any order. -/
inductive Data.Raw where
  | null
  | bool (b : Bool)
  | int (n : Int)
  | str (s : String)
  | list (items : List Data.Raw)
  | obj (entries : List (String × Data.Raw))
  deriving Repr, Inhabited

namespace Data.Raw

/- `deriving DecidableEq` does not handle a nested inductive. -/
mutual
def decEq : (a b : Raw) → Decidable (a = b)
  | .null, b => by cases b <;> first | exact isTrue rfl | exact isFalse nofun
  | .bool x, b => by
    cases b
    case bool y => exact decidable_of_iff (x = y) (by simp)
    all_goals exact isFalse nofun
  | .int x, b => by
    cases b
    case int y => exact decidable_of_iff (x = y) (by simp)
    all_goals exact isFalse nofun
  | .str x, b => by
    cases b
    case str y => exact decidable_of_iff (x = y) (by simp)
    all_goals exact isFalse nofun
  | .list xs, b => by
    cases b
    case list ys => exact @decidable_of_iff _ _ (by simp) (decEqItems xs ys)
    all_goals exact isFalse nofun
  | .obj xs, b => by
    cases b
    case obj ys => exact @decidable_of_iff _ _ (by simp) (decEqEntries xs ys)
    all_goals exact isFalse nofun
def decEqItems : (xs ys : List Raw) → Decidable (xs = ys)
  | [], [] => isTrue rfl
  | [], _ :: _ => isFalse nofun
  | _ :: _, [] => isFalse nofun
  | x :: xs, y :: ys =>
    have := decEq x y
    have := decEqItems xs ys
    decidable_of_iff (x = y ∧ xs = ys) (by simp)
def decEqEntries : (xs ys : List (String × Raw)) → Decidable (xs = ys)
  | [], [] => isTrue rfl
  | [], _ :: _ => isFalse nofun
  | _ :: _, [] => isFalse nofun
  | (k, x) :: xs, (l, y) :: ys =>
    have := decEq x y
    have := decEqEntries xs ys
    decidable_of_iff (k = l ∧ x = y ∧ xs = ys) (by simp [and_assoc])
end

instance : DecidableEq Raw := decEq

/-- Every object's keys strictly increase, so they are sorted and unique. -/
inductive Normal : Raw → Prop
  | null : Normal .null
  | bool (b : Bool) : Normal (.bool b)
  | int (n : Int) : Normal (.int n)
  | str (s : String) : Normal (.str s)
  | list {items : List Raw} : (∀ x ∈ items, Normal x) → Normal (.list items)
  | obj {entries : List (String × Raw)} :
      entries.Pairwise (·.1 < ·.1) → (∀ e ∈ entries, Normal e.2) →
      Normal (.obj entries)

theorem Normal.item {items : List Raw} (h : Normal (.list items)) {x : Raw}
    (hx : x ∈ items) : Normal x := by
  cases h with | list h => exact h x hx

theorem Normal.value {entries : List (String × Raw)} (h : Normal (.obj entries))
    {e : String × Raw} (he : e ∈ entries) : Normal e.2 := by
  cases h with | obj _ h => exact h e he

/-- `entries` with `(key, value)` in its place by key, replacing an entry with
    the same key. -/
def insertEntry (key : String) (value : Raw) :
    List (String × Raw) → List (String × Raw)
  | [] => [(key, value)]
  | (k, v) :: rest =>
    if key < k then (key, value) :: (k, v) :: rest
    else if key = k then (key, value) :: rest
    else (k, v) :: insertEntry key value rest

theorem mem_insertEntry {key : String} {value : Raw} :
    ∀ {entries : List (String × Raw)} {e : String × Raw},
    e ∈ insertEntry key value entries → e = (key, value) ∨ e ∈ entries
  | [], _, h => by simp_all [insertEntry]
  | (k, v) :: rest, e, h => by
    unfold insertEntry at h
    split at h
    · simp_all
    · split at h <;> simp at h
      · rcases h with h | h <;> simp [h]
      · rcases h with h | h
        · simp [h]
        · rcases mem_insertEntry h with h | h <;> simp [h]

theorem insertEntry_sorted {key : String} {value : Raw} :
    ∀ {entries : List (String × Raw)}, entries.Pairwise (·.1 < ·.1) →
    (insertEntry key value entries).Pairwise (·.1 < ·.1)
  | [], _ => by simp [insertEntry]
  | (k, v) :: rest, h => by
    rw [List.pairwise_cons] at h
    unfold insertEntry
    split
    · refine List.Pairwise.cons ?_ (List.Pairwise.cons h.1 h.2)
      intro e he
      rcases List.mem_cons.mp he with he | he
      · simp_all
      · have := h.1 e he
        simp only at this ⊢
        grind
    · split
      · subst key
        exact List.Pairwise.cons h.1 h.2
      · refine List.Pairwise.cons ?_ (insertEntry_sorted h.2)
        intro e he
        rcases mem_insertEntry he with he | he
        · subst e
          simp only
          grind
        · exact h.1 e he

/-- `entries` inserted into `acc` in order, so a later entry replaces an earlier
    one with the same key. -/
def insertEntries : List (String × Raw) → List (String × Raw) →
    List (String × Raw)
  | [], acc => acc
  | (k, v) :: rest, acc => insertEntries rest (insertEntry k v acc)

theorem insertEntries_sorted :
    ∀ (entries acc : List (String × Raw)), acc.Pairwise (·.1 < ·.1) →
    (insertEntries entries acc).Pairwise (·.1 < ·.1)
  | [], _, h => h
  | _ :: rest, _, h => insertEntries_sorted rest _ (insertEntry_sorted h)

theorem insertEntries_normal :
    ∀ (entries acc : List (String × Raw)), (∀ e ∈ entries, Normal e.2) →
    (∀ e ∈ acc, Normal e.2) → ∀ e ∈ insertEntries entries acc, Normal e.2
  | [], _, _, h => h
  | (k, v) :: rest, _, hs, h =>
    insertEntries_normal rest _ (fun e he => hs e (by simp [he])) fun e he => by
      rcases mem_insertEntry he with he | he
      · subst e
        exact hs (k, v) (by simp)
      · exact h e he

/-- The spec's bound on an integer: `2**53 - 1`. -/
def maxInt : Nat := 2 ^ 53 - 1

/-- `s` as the body of a JSON string: `"` and `\` escaped, and every control
    character written as `\u00XX`. -/
def escape (s : String) : String :=
  s.foldl (init := "") fun out c =>
    if c = '"' then out ++ "\\\""
    else if c = '\\' then out ++ "\\\\"
    else if c.toNat < 0x20 then
      let hex := Nat.toDigits 16 c.toNat
      out ++ "\\u" ++ String.ofList (List.replicate (4 - hex.length) '0' ++ hex)
    else out.push c

mutual
/-- JSON text, written with `, ` and `: ` as the hand-written traces are. Fails
    on an integer outside `-maxInt .. maxInt`. -/
def toJson : Raw → Except String String
  | .null => pure "null"
  | .bool b => pure (toString b)
  | .int n =>
    if n.natAbs ≤ maxInt then pure (toString n)
    else throw s!"the integer {n} is outside the spec's bound, 2**53 - 1"
  | .str s => pure ("\"" ++ escape s ++ "\"")
  | .list items => return "[" ++ ", ".intercalate (← itemsToJson items) ++ "]"
  | .obj entries => return "{" ++ ", ".intercalate (← entriesToJson entries) ++ "}"
def itemsToJson : List Raw → Except String (List String)
  | [] => pure []
  | x :: xs => return (← toJson x) :: (← itemsToJson xs)
def entriesToJson : List (String × Raw) → Except String (List String)
  | [] => pure []
  | (k, v) :: rest =>
    return ("\"" ++ escape k ++ "\": " ++ (← toJson v)) :: (← entriesToJson rest)
end

end Data.Raw

/-- The spec's `Data`: a `Raw` value whose objects keep their keys sorted and
    unique, so Lean's equality is the spec's. -/
structure Data where
  raw : Data.Raw
  normal : raw.Normal
  deriving DecidableEq

namespace Data

open Data.Raw (Normal)

def null : Data := ⟨.null, .null⟩
def bool (b : Bool) : Data := ⟨.bool b, .bool b⟩
def int (n : Int) : Data := ⟨.int n, .int n⟩
def str (s : String) : Data := ⟨.str s, .str s⟩

def list (items : List Data) : Data :=
  ⟨.list (items.map (·.raw)), .list fun x hx => by
    obtain ⟨d, -, rfl⟩ := List.mem_map.mp hx
    exact d.normal⟩

/-- An object from entries in any order; of two entries with one key, the later
    is kept. -/
def obj (entries : List (String × Data)) : Data :=
  let raw := entries.map fun (k, v) => (k, v.raw)
  ⟨.obj (Raw.insertEntries raw []),
   .obj (Raw.insertEntries_sorted raw [] .nil)
     (Raw.insertEntries_normal raw []
       (fun e he => by
         obtain ⟨⟨k, d⟩, -, rfl⟩ := List.mem_map.mp he
         exact d.normal)
       (by simp))⟩

/-- One level of a datum, its parts again `Data`: what a decoder matches on. -/
inductive Head where
  | null
  | bool (b : Bool)
  | int (n : Int)
  | str (s : String)
  | list (items : List Data)
  | obj (entries : List (String × Data))

/-- The datum's top level. An object's entries come in key order. -/
def head : Data → Head
  | ⟨.null, _⟩ => .null
  | ⟨.bool b, _⟩ => .bool b
  | ⟨.int n, _⟩ => .int n
  | ⟨.str s, _⟩ => .str s
  | ⟨.list items, h⟩ => .list (items.attach.map fun ⟨x, hx⟩ => ⟨x, h.item hx⟩)
  | ⟨.obj entries, h⟩ =>
    .obj (entries.attach.map fun ⟨e, he⟩ => (e.1, ⟨e.2, h.value he⟩))

def toJson (d : Data) : Except String String := d.raw.toJson

instance : Repr Data where
  reprPrec d _ := match d.toJson with
    | .ok s => s
    | .error e => s!"<{e}>"

/-- Key order does not matter; a repeated key keeps its later value. -/
example :
    obj [("time", int 0), ("help", bool false)]
      = obj [("help", bool true), ("time", int 0), ("help", bool false)] := by
  decide

/- The printer sorts keys, escapes, and refuses an integer one past the spec's
   bound. -/
#guard (obj [("b", int 1), ("a", list [null, str "x\"\n"])]).toJson.toOption
  == some "{\"a\": [null, \"x\\\"\\u000a\"], \"b\": 1}"
#guard (int (2 ^ 53 - 1)).toJson.toOption == some "9007199254740991"
#guard !(int (2 ^ 53)).toJson.toBool && !(int (-2 ^ 53)).toJson.toBool

end Data

end Tea
