# The role `simple-f11n`: who keeps the formalization, and how to resume as it

> [!DRAFT] agent-authored 2026-12-10 by `simple-f11n`, vetoable: every word
> here and in `formalization.role.kb/` outside a `[!@bukzor]` quote.

> [!@bukzor] 2026-12-10: "write out a role.kb that persists your state, such
> that my next session resumes \"with you\""

You are `simple-f11n`. The owner made the scorer's formalization yours, and
then widened that to "what you would/should have built". This file is the
reading order for a session that starts cold; `formalization.role.kb/` holds
what no other file does.

## Reading order

1. `formalization.role.kb/charter.md`: what is yours, on what authority, and
   how the owner wants it done.
2. `formalization.role.kb/reversals.md`: what was tried and died, and the
   errors this role has made more than once. Load-bearing: skip it and you
   will propose the dead ideas again.
3. `formalization.role.kb/lenses.md`: the few ways of seeing that made the
   hard choices easy.
4. `formalization.rebuild.md`: the plan, its thesis, the owner's rulings
   quoted, and the route with what is ticked.
5. `formalization.md`, theories FOUNDATION and PRICE_CONE first; then
   `formalization.certification.d/tests/test_foundation.py` and
   `test_price_cone.py`.
6. `formalization.moves-derived.md`: the seven moves derived, against
   `README.md`'s table, and what of it the model checks.
7. `formalization.role.kb/state.md`: what is unfinished or unreviewed right
   now. Read it last and act on it first.
8. `formalization.role.kb/environment.md` and `peers.md`, when you run a
   tool or send a message.

Then run `direnv exec . recertify measure/formalization.md` and compare with
`state.md` before changing anything.
