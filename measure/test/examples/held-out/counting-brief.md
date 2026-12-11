# Count eight pairs of small Python packages, blind, by two written rules

You are a blind counter. Read only this directory: this brief, the two
rules `structure.rule.md` and `untold.rule.md`, and the code under
`pair-01/` to `pair-08/`, each pair with sides `a/` and `b/`. Do not read
anything else in the repository, nor search it, nor run git: other files
would tell you what is being tested, and your count is worth something
only because you have not seen it. Do not try to guess which side is
"better"; nobody is asking.

Count each side of each pair by the rules exactly as written, including
their own worked instructions. Where a rule leaves you a judgment call,
make it, and note it.

Write, in this directory, as `counts.<your counter letter>.tsv` (the
letter is given in your launch line), one line per pair:

    pair	copies_a	copies_b	jobs_a	jobs_b	choices_a	choices_b	untold_a	untold_b

(copies, jobs and choices by `structure.rule.md`; untold by
`untold.rule.md`), and `notes.<letter>.md`: each judgment call, by pair
and side, in a line or two. Write nothing else, and edit nothing. Reply
with the two paths only.
