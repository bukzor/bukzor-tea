# 2 pairs to judge

Each pair is one program written two ways, side A in `A.md` and side B in
`B.md`, under the same `## Pair N` heading:

    vimdiff A.md B.md

Which side is simpler, or is there no clear difference? Then: how clear is
it? A tie means "no clear difference", not "exactly equal". Judge each
pair alone, in the world its heading states. Where it states none, each
side is the whole program: no code outside it refers to it, and it imports
nothing but the standard library. A function nothing in it calls is only
where the program starts.

Write your verdicts in `verdicts.md`. Leave commentary anywhere: in
`verdicts.md` under the pair, or inline in `A.md` or `B.md` beside the line
it is about. The code here is a copy, and editing it changes nothing.

Nothing outside this directory is needed. Files beside it (`KEY.md`, a
README, any predictions) give away the sides or what was predicted: open
them only after you're done.
