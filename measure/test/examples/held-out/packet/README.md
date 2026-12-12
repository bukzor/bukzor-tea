# Eight pairs to judge

Each pair is one program written two ways, side A in `A.md` and side B in
`B.md`, under the same `## Pair N` heading:

    vimdiff A.md B.md

The question is the same as last time: which side is simpler, or is
there no clear difference? Then: how clear is it? A tie means "no clear
difference", not "exactly equal".

Write your verdicts in `verdicts.md`. Leave commentary anywhere you like:
in `verdicts.md` under the pair, or inline in `A.md` or `B.md` beside the
line it is about. The code here is a copy, and editing it changes nothing.

Judge each pair alone and as a whole program. Each side is the whole program: no code outside it refers
to it, and it imports nothing but the standard library. A function
nothing in it calls is only where the program starts. Nothing else in the
directory above is needed. `KEY.md`, `README.md`, `design-019.md`, and
the formalization's predictions give away the sides or what was
predicted, so open them only after you're done.
