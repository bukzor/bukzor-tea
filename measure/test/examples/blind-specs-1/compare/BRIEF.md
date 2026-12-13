# Read the decisions two specs yield, by one rule

Read only this directory: this brief, `decision.rule.md`, and `pair-01/` to
`pair-04/`. Each pair holds two variants of a small package (`x/`, `y/`) and
two specs of its requirements (`spec-1.md`, `spec-2.md`), written
independently; they may name the variants differently (`a`/`b` or `x`/`y`):
match them to `x/` and `y/` by the code. Read nothing else in the
repository, nor search it, nor run git. Nobody is asking which variant is
better.

For each pair, apply `decision.rule.md` to each spec separately and list the
decisions it yields. Then compare the two lists: the same decisions (up to
wording), or which decisions one has and the other lacks, or splits or
merges differently. A difference in wording alone is no difference.

Write `compare.md` in this directory: per pair, the two lists, then one
line, `same` or `differ: <what>`. Last, one line overall: `all same` or
`some differ`. Write nothing else, edit nothing, commit nothing. Reply with
the path only.
