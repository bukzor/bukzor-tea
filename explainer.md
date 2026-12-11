# The explainer: what is known, and how firmly

Written for the owner. Everything else in this repository is written for
agents; this says, in plain words, what that work has established and what
it has not. It holds no knowledge of its own: each answer points at the
record that makes it true, and where the two disagree the record is right
and this is stale.

## How to read it

`explainer.kb/` holds one collection per body of work. In each:

- `questions.kb/` is the walk-through, read in the order of its numbers.
  Each file answers one question: the answer, why it stands as it does, what
  supports it, and what would change it.
- `glossary.kb/` defines each term an answer uses that is the work's own.
  Such a term is in *italics* where an answer first uses it.

To see what has changed in what is known, read the diff:
`git log -p explainer.kb/`.

## How an answer stands

Each question names one of five standings.

- settled: the owner has ruled, or it is proved. Nothing in view would
  change it.
- supported: evidence holds it up and none found goes against it.
- proposed: someone has put it forward and it is not yet tested.
- open: the evidence does not decide it.
- withdrawn: it was held and is not now. The answer says what replaced it.

## How it stays true

Each answer names the records it rests on. `explainer.check.py` fails when
a claim an answer cites has been removed or struck from its ledger, or a
file it cites is gone, and lists what has changed beneath each answer since
the explainer's last commit. Each commit to `explainer.kb/` says all of it
was checked against the records as they then stood.
