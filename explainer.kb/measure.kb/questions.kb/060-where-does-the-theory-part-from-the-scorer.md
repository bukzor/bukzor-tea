---
standing: supported
checked-at: 8116e34
cites:
  - measure/formalization.moves-derived.md
  - measure/claims.md#SHARE_NEVER_GAINS
  - measure/claims.md#BUNDLE_UNSCORED
  - measure/claims.md#UNTOLD_PRICE
  - measure/claims.md#UNTOLD
  - measure/formalization.md#CHOICE_IS_USE
  - measure/test/examples/unjudged/README.md
---

# Where does the theory part from the scorer?

The *scorer* is the program; the theory is an account of what a program
should count. They agree on most of the *moves* and differ in four places.

- A *part*. The scorer gives every part at least one *case*, which acts as
  a price on having a part at all. So it never favours moving a small rule
  into a shared function, however many callers there are. The theory prices
  no part.
- A bundle. The scorer has no cost for two unrelated *concerns* in one
  part: with no caller, bundled and split score the same. The theory
  charges each user a *traced fact* for the concern it does not need.
- A choice. The scorer counts a name passed as an argument and does not
  count a literal such as `True`. The theory counts either as a *use*.
- What an untold fact costs. The scorer charges two names for each. Its own
  ledger says nothing picks two over three. The theory says only that it
  costs more than one use.

Against the scorer's table of moves, the theory's page agrees on every row
but one: the table counts "more parts" as a cost of a cut, and the theory
does not.

## Why it stands as supported

The scorer's side is in its ledger and was found by building the unjudged
pairs. The theory's side is on its page.

## What would change it

Your verdicts on the unjudged pairs, which set the two against each other
on purpose; and whichever of them is then amended.
