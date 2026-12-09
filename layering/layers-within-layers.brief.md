# Brief: layers within layers

> [!DRAFT] agent-authored 2026-12-09 by the session `python-layering`, at the
> owner's word: "Write a brief, then ask boss to spawn a session for it." For
> a session of its own, with the owner. A brief is a best guess and no
> ruling.

## The question

What is a layer's inside, and who is it for? The owner:

> The way I see it, tea is the "strict layer" and core/derived/record are its
> implementation details, not separate layers (or at least not to upstream
> users). Perhaps my mental model is layers within layers? layered layers?
>
> Remember that python submodules are not layers. At least, mostly not.
> Separately: _should_ they be?
>
> I feel like we have to get this fully straight before we proceed too much
> further.

The primary purpose is a general understanding, stated so the policy can
say it once. The particular collisions below must come out answered by it,
and must not shape it: "take care to not overfit to answering them".

## What exists

- [The policy](policy.md), a claim ledger. It says layers nest (NESTING),
  and little about what nesting means: whether an inner layer is visible
  from outside its parent, whether the rules apply to it alike, what the
  parent's facade is to the inner layers. Its Python lowering
  ([python-claims.md](python-claims.md), NEST_LOWER) has a nested layer as a
  distribution of its own.
- `python/tea`, where `python/layering.py` declares `tea/core`,
  `tea/derived`, `tea/record` and `tea/host` as layers with edges, and `tea`
  above them. [The probe](python-tea.md) reads them so.
- [The benefits](benefits.md), with five proved in [Lean](lean/README.md)
  over a flat graph of layers: no nesting is modelled.

## Collisions a general answer must settle

- **The public interface.** `tea/tea.py` gives a program 14 names defined in
  `core`, `derived` and `record`. The owner's ruling in the Python's ledger
  is that the public interface is `tea/tea.py` (they would use `__init__.py`
  if importing a submodule didn't run it; they expect few other languages to
  want this). The policy's OWN_TYPES, also the owner's, says a layer gives
  no types but its own, and a re-export needs at least a newtype. If `tea`
  is the layer and the three are its inside, nothing collides. If the three
  are layers, the two rulings do (OWN_NAMES, SPAN, open in the policy).
- **A role alias.** The store's `Price` is `money`'s Amount under the
  store's name, on purpose (ALIAS). The same shape between two layers that
  are plainly separate.
- **Whether the world side is one layer or follows the nesting.** The owner
  rules the world side is a layer and not a strict layer (WORLD_SIDE). The
  probe's listing has `bkz/world/tea/core` beside `bkz/strict/tea/core`.
- **What is checked.** `layering.py` holds every import to the declared
  edges among the inner layers, and each inner layer has its tests and its
  testing as groups. If inner layers are implementation details, which of
  the policy's rules and benefits still apply inside, and which only at the
  outer boundary?
- **What a Python submodule is.** "Mostly not" a layer; whether it should
  be. The policy's goal that small layers be cheap (CHEAP), and the measured
  cost of a distribution per layer ([kids' finance](kids-finance.md),
  LAYER_COST), bear on it.
- **A ball of hair within a layer.** The owner wants that prevented too,
  eventually (HAIR_WITHIN); an inner layering is the policy's only present
  answer (HAIRBALL in the benefits).

## Bound up with it

The words. The owner: "we are starting to need to revisit this naming,
pretty badly"; "a layer" against "a strict layer" reads poorly (NAMES).
Whatever inner and outer layers are called is part of the answer.

## Wanted back

- The understanding, in a few claims the policy can hold, each `?` for the
  owner to rule, with what each would change in `python/tea` and in the
  Lean model.
- Each collision above, answered from it.
- What stays open.

## Not wanted

Changes to `python/`, or to the policy's ledgers, before the owner rules.
