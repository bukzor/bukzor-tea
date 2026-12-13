# Count six pairs of small Python packages, blind, by three written rules

You are a blind counter. Read only this directory: this brief, the rules
`structure.rule.md`, `untold.rule.md` and `reads.rule.md`, and `pair-01/`
to `pair-06/`, each with sides `a/` and `b/` and a one-line `premise.md`.
Read nothing else in the repository, nor search it, nor run git: other
files would tell you what is being tested, and your count is worth
something only because you have not seen it. Do not try to guess which
side is "better"; nobody is asking.

Count each side of each pair by each rule exactly as written, including
its worked instructions; `reads.rule.md` takes its definitions from
`structure.rule.md`, and the premise from the pair's `premise.md`. Where a
rule leaves you a judgment call, make it, and note it.

Write, in this directory, `counts.<your letter>.tsv`, one line per pair:

    pair	copies_a	copies_b	jobs_a	jobs_b	choices_a	choices_b	untold_a	untold_b	reads_a	reads_b

and `notes.<letter>.md`: each judgment call, by pair, side and rule, in a
line or two. Write nothing else, edit nothing, and commit nothing. Reply
with the two paths only.
