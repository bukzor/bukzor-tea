---
standing: proposed
checked-at: 2d9d661
cites:
  - measure/simpler.md#GEOMETRIC
  - measure/simpler.md#SIMPLER
  - measure/formalization.md#THREE_QUANTITIES
  - measure/formalization.md#UNNEEDED_TRACED
  - measure/formalization.md#CHOICE_IS_USE
  - measure/formalization.moves-derived.md
---

# What does "simpler" mean here?

There are two answers, one beneath the other.

Yours, which is settled because it is your ruling: a design is simpler as
more of it lies in sections a reader grasps quickly and correctly alone,
joined by thin *waists*.

The candidate theory, which tries to make yours countable: a design costs
its reader three things and nothing else.

- a *case*, for each situation a piece of code tells apart
- a *use*, for each reference to something defined elsewhere, a choice
  passed at a call among them
- a *traced fact*, for each thing the reader must find that the code does
  not tell, and for each *concern* of a *part* that a user of the part does
  not need

The lower total is the simpler design. Your waist picture comes out of the
last clause: cutting a part in two costs a use for each user who needs both
halves, and saves a traced fact for each who needs only one.

## Why it stands as proposed

The theory was written on 2026-12-11 and its three claims are marked open
in their *ledger*. It has been tried against the judged pairs it was chosen
from, and against nothing else yet.

## What supports it

- It ranks every *judged pair* that the fuller count of seven things ranks.
- Stated first without its last clause, it failed: no cut ever paid. The
  clause that mended it added no new *price*, and made a separate price for
  bundling unnecessary.
- The one page that states it, each *move* derived from it, is "By one
  theory" in `measure/formalization.moves-derived.md`.

## What would change it

- Your verdicts on the twelve unjudged pairs (question 070).
- A move it cannot account for. Two things are already known to be outside
  it (question 050).
- Your ruling on whether a name that tells nothing is an untold fact, which
  the scorer's ledger is waiting on.
