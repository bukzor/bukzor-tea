import Policy.Contained

/-!
# Kids' finance as a model of CONTAINED

The layers and edges of `layering/kids-finance.md` ("The model, as lowered"),
in its two variants: iou and store pass money's Amount on, or give opaque types
of their own, each with its exit back to Amount (`in_money()`, EXIT). Test
layers are left out: each sees what its layer declares (TEST_INHERITS), so a
change to money can break it wherever its layer is a declarer of money.

What is proved: both variants keep SKIP and PASS_OR_WRAP; every layer that
declares a wrapper declares money too, so the stop never applies; and the
layers a change to money can break are the same in both, money's declarers.
-/

namespace Policy.KidsFinance

open Policy.Contained

inductive K
  | money | iou | store | binding | bank | child | parent | world | family | toybank
  deriving DecidableEq

open K in
/-- The declared edges, as the listing gives them. -/
def edge : K → K → Bool
  | iou, money | store, money
  | binding, toybank
  | bank, money | bank, binding
  | child, money | child, iou | child, store
  | parent, money | parent, iou | parent, bank | parent, binding
  | world, toybank | world, binding
  | family, toybank | family, money | family, bank | family, child | family, parent
  | family, world => true
  | _, _ => false

inductive Ty
  | amount | coin | bill
  | iouNote | iouSum
  | item | price | payment | change
  | openAccount | deposit | accountNumber
  | guardian
  | jars | claim | debt
  | toybankAccount
  deriving DecidableEq

open Ty in
def home : Ty → K
  | amount | coin | bill => .money
  | iouNote | iouSum => .iou
  | item | price | payment | change => .store
  | openAccount | deposit | accountNumber => .binding
  | guardian => .bank
  | jars | claim | debt => .child
  | toybankAccount => .toybank

open Ty in
/-- What each facade mentions when iou and store pass Amount on. The store's
Price, Payment and Change are aliases, so they are Amount. -/
def givesPass : K → Ty → Bool
  | .money, amount | .money, coin | .money, bill => true
  | .iou, iouNote | .iou, amount => true
  | .store, item | .store, amount => true
  | .binding, openAccount | .binding, deposit | .binding, accountNumber
  | .binding, toybankAccount => true
  | .bank, guardian | .bank, amount | .bank, accountNumber => true
  | .child, jars | .child, claim | .child, debt | .child, amount | .child, iouNote
  | .child, item => true
  | .parent, amount | .parent, iouNote | .parent, accountNumber => true
  | .world, openAccount | .world, deposit | .world, toybankAccount => true
  | _, _ => false

open Ty in
/-- When iou and store wrap: each gives opaque types of its own, and Amount
still, through its exit. -/
def givesWrap : K → Ty → Bool
  | .iou, iouSum => true
  | .store, price | .store, payment | .store, change => true
  | k, t => givesPass k t

def model (gives : K → Ty → Bool) : Layering K Ty where
  declares a b := edge a b = true
  names a b := edge a b = true
  home := home
  gives a t := gives a t = true

def passing := model givesPass
def wrapping := model givesWrap

theorem passing_keeps_the_rules : SKIP passing ∧ PASS_OR_WRAP passing := by
  refine ⟨fun _ _ h => h, ?_⟩
  intro a t
  show givesPass a t = true → home t = a ∨ edge a (home t) = true
  cases a <;> cases t <;> decide

theorem wrapping_keeps_the_rules : SKIP wrapping ∧ PASS_OR_WRAP wrapping := by
  refine ⟨fun _ _ h => h, ?_⟩
  intro a t
  show givesWrap a t = true → home t = a ∨ edge a (home t) = true
  cases a <;> cases t <;> decide

/-- Every layer that declares a wrapper (iou, store) declares money too. -/
theorem stop_never_applies (c a : K) (h : edge c a = true) (ha : a = .iou ∨ a = .store) :
    edge c .money = true := by
  rcases ha with e | e <;> subst e <;> revert h <;> cases c <;> decide

/-- The wrappers pass money's Amount on all the same, by their exits. -/
theorem wrappers_pass_money_on :
    passesOn wrapping .iou .money ∧ passesOn wrapping .store .money :=
  ⟨⟨by decide, .amount, rfl, rfl⟩, ⟨by decide, .amount, rfl, rfl⟩⟩

/-- Every layer above a declarer of money declares money itself. -/
theorem above_money (c a : K) (h₁ : edge c a = true) (h₂ : edge a .money = true) :
    edge c .money = true := by
  revert h₁ h₂; cases c <;> cases a <;> decide

/-- What a change to money can break, in a model of either variant: exactly
the layers that declare money. -/
theorem breaks_exactly_the_declarers (gives : K → Ty → Bool)
    (hP : PASS_OR_WRAP (model gives)) (c : K) :
    canBreak (model gives) .money c ↔ (c ≠ .money ∧ edge c .money = true) := by
  constructor
  · intro h
    refine ⟨h.1, ?_⟩
    rcases contained (model gives) (fun _ _ h => h) hP .money c h with hd | ⟨a, hca, ham, _⟩
    · exact hd
    · exact above_money c a hca ham
  · intro ⟨hc, he⟩
    exact ⟨hc, .inl he⟩

/-- Wrapping contained nothing: the two variants can break the same layers. -/
theorem wrapping_contains_nothing (c : K) :
    canBreak wrapping .money c ↔ canBreak passing .money c :=
  (breaks_exactly_the_declarers givesWrap wrapping_keeps_the_rules.2 c).trans
    (breaks_exactly_the_declarers givesPass passing_keeps_the_rules.2 c).symm

end Policy.KidsFinance
