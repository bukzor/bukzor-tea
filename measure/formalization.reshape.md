# Reshaping the scorer's formalization so its structure can be seen

> [!DRAFT] agent-authored 2026-12-10 by `simple-f11n`, vetoable. A plan this
> session runs inside its own paths (`measure/formalization.*`) with its own
> sub-agents, in the form of `Skill(subagent-handoffs)`.

> [!@bukzor] 2026-12-10, to `simple-f11n`: "\"the formalization\" is now yours
> to maintain, improve."

> [!@bukzor] 2026-12-10, of how to proceed, given "my competing priorities:
> minimality, correctness, intelligibility": "To me, all three are helped by
> finding a very small core, then building up to the formalizations we
> need/want in small layers. Or something." Then: "i didn't meant to suggest a
> singular core or a linear progression of layers. In reality, i'd expect it's
> a graph." And: "my 'cores, layers' is only gestural / actual terminology,
> organization entirely TBD -- do what's best".

## Goal

`formalization.md` and its tests, organized so that a reader can see which
few things everything rests on, what is built on them and in what order, and
what each piece is there for; with nothing in it that the rest does not need.
The owner's three priorities judge every step: minimality, correctness,
intelligibility.

## Where it stands

At "CLAUDE.md: simple-f11n takes design-scorer-lean's row" (d4f692b):
`recertify measure/formalization.md` passes 38 tests, and 22 of 49 claims are
certified by one. The ledger is one nested list under three theories
(PIPELINE, ACCOUNTING, PROPERTY_CHECKS) and a head of method claims. No
account exists of which claims are foundations, which are consequences, and
which could go.

## Route

Propose before changing. `measure/claims.md` and `measure/simpler.md`
(`design-scorer`'s) cite 22 of this ledger's labels, and the owner reads the
proposal first, so no unit edits the ledger until a proposal is accepted.

- [ ] 001, the factoring proposed:
  [`formalization.reshape.kb/2026-12-10-001-factoring-proposed.md`](formalization.reshape.kb/2026-12-10-001-factoring-proposed.md)
- [ ] the owner reads it; what they accept becomes the next units, one small
  change to the ledger each, `recertify` after every one

## Success

The owner can say, from the reshaped ledger alone, what the formalization
rests on and what any one claim is for; `recertify` passes; and no claim
remains that nothing needs.
