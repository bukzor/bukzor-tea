# questions.kb -- one question the owner asks, per file

A file is a question the owner asked or would ask on reading the others,
numbered in reading order, with gaps left for later ones. Its body is, in
order: the answer in a few plain lines, why it stands as it does, what
supports it, what would change it. `standing:` is one of the five defined in
`/explainer.md`. `checked-at:` is the commit the answer was last read
against, and `cites:` each record it rests on, as a path from the
repository's root, with `#LABEL` for a ledger's claim.

Not a question: a term (the glossary), or an agent's open item (its own
plan). When an answer changes, rewrite it as it now stands; the diff is the
history.
