---
standing: proposed
checked-at: 8116e34
cites:
  - measure/formalization.moves-derived.md
  - measure/formalization.md#UNNEEDED_TRACED
  - measure/formalization.md#CHOICE_IS_USE
  - measure/formalization.md#THRESHOLDS_OPEN
  - measure/formalization.unjudged-predictions.md
---

# When does each move pay?

By the candidate theory, as follows. "Decided" means the judged pairs
*force* it once the theory is assumed; "open" means they do not.

- Cut, and its opposite, fold. A cut costs a *use* for each user that
  crosses it and saves a *traced fact* for each that does not.
  - decided: it pays where at most half the users cross, and never where
    all do. Between is open.
- Lower, and its opposite, lift. Moving a rule into what all users share
  saves its *cases* in each user that had a copy. Where only some want it,
  it goes behind a flag, which costs a case and a use in every user.
  - open.
- Generalize, and its opposite, restrict. Several special rules made one
  save cases and cost each user a use to say which. With one user it always
  loses where the general rule is wider.
  - open at the smallest instance.
- Split a part whose rules are tangled. It saves the product of their cases
  less the sum, and costs a use for each piece.
  - decided: two by two never pays. Three by three pays if a part that only
    calls the pieces costs nothing, and is open if it costs a case.
- Re-represent. Fewer cases always pays. A fact told where it was traced
  always pays. The same cases shown the same way is a tie.
- Drop, and defer. What nothing uses is pure gain. What users needed comes
  back as a copy in each, or as a fact each must trace.
- The four degrees of holding a rule. Eliminated costs nothing; named once
  costs the rule and a use per user; restated costs a copy per user. A copy
  kept with a check that it agrees has no account.

Nearly everything open turns on one ratio: a use against a case.

## Why it stands as proposed

It is derived from a theory that is itself proposed (question 010). The
derivations are checked in the model; no judge has seen them.

## What would change it

- Your verdicts on the three unjudged pairs that measure a use against a
  case.
- A change to the theory's last clause, on which the cut's rule rests.
